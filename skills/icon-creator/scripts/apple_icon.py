#!/usr/bin/env python3
"""Package layered Apple artwork and verify it using local Xcode tools."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import plistlib
import re
import shutil
import struct
import subprocess
import tempfile
import xml.etree.ElementTree as ET
import brand
import styles

PLATFORMS = {"iphone": ("iOS", "iphoneos"), "ipad": ("iOS", "iphoneos"),
             "mac": ("macOS", "macosx"), "watch": ("watchOS", "watchos")}
VIEWS = ["Default", "Dark", "ClearLight", "ClearDark", "TintedLight", "TintedDark"]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def execute(*args):
    p = subprocess.run([str(v) for v in args], stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, text=True)
    if p.returncode:
        raise RuntimeError(f"{args[0]} exited {p.returncode}\n{p.stdout}")
    return p.stdout.strip()


def targets(specs):
    result = {}
    for spec in specs:
        device, _, version = spec.partition("=")
        require(device in PLATFORMS and re.fullmatch(r"\d+(\.\d+){0,2}", version),
                f"Expected device=minimumOS, got {spec}")
        key = PLATFORMS[device]
        devices, minimum = result.setdefault(key, ([], version))
        require(minimum == version and device not in devices, "Check duplicate devices or iOS minima")
        devices.append(device)
    return result


def fill(colors):
    stops = []
    for item in colors.split(","):
        require(re.fullmatch(r"#[a-fA-F0-9]{6}", item), "Use #RRGGBB or #RRGGBB,#RRGGBB")
        stops.append("srgb:" + ",".join(f"{x/255:.6f}" for x in bytes.fromhex(item[1:])) + ",1")
    require(1 <= len(stops) <= 2, "Expected one or two colors")
    return {"solid": stops[0]} if len(stops) == 1 else {"linear-gradient": stops}


def compose(art, light, dark, platforms, dest, material):
    require(1 <= len(art) <= 4, "Use 1–4 layer groups, or supply an edited .icon for grouped artwork")
    square = [p for p, _ in platforms if p != "watchOS"]
    supported = {}
    if square:
        supported["squares"] = "shared" if len(square) == 2 else square
    if any(p == "watchOS" for p, _ in platforms):
        supported["circles"] = ["watchOS"]
    spec = {"supported-platforms": supported, "groups": [],
            "fill-specializations": [{"value": fill(light)}, {"appearance": "dark", "value": fill(dark)}]}
    assets = dest / "Assets"
    assets.mkdir(parents=True)
    for source in reversed(art):
        target = assets / source.name
        require(not target.exists() and source.is_file(), f"Missing or duplicate artwork: {source}")
        shutil.copyfile(source, target)
        spec["groups"].append({
            "name": source.stem,
            "layers": [{"name": source.stem, "image-name": source.name, "glass": material["glass"]}],
            "shadow": {"kind": "neutral", "opacity": material["shadowOpacity"]},
            "specular": material["specular"], "translucency": {"enabled": False, "value": 0.5}})
    (dest / "icon.json").write_text(json.dumps(spec, indent=2, ensure_ascii=False) + "\n")


def png_size(path):
    with path.open("rb") as f:
        header = f.read(24)
    require(header.startswith(b"\x89PNG\r\n\x1a\n") and len(header) == 24, f"Invalid PNG: {path}")
    return struct.unpack(">II", header[16:])


def inspect(icon, layers):
    doc = json.loads((icon / "icon.json").read_text())
    groups = doc["groups"]
    require(1 <= len(groups) <= 4, "Expected 1–4 groups")
    layers.mkdir()
    index = []
    for n, group in enumerate(reversed(groups), 1):
        require(group["layers"], f"Group {n} is empty")
        for obj in reversed(group["layers"]):
            name = obj.get("image-name")
            require(name and Path(name).name == name, f"Missing or invalid image reference in group {n}")
            path = icon / "Assets" / name
            require(path.is_file(), f"Missing layer {name}")
            if path.suffix.lower() == ".svg":
                root = ET.parse(path).getroot()
                require(root.tag.split("}")[-1] == "svg", f"Invalid SVG: {name}")
                for el in root.iter():
                    require(el.tag.split("}")[-1] not in {"text", "script", "foreignObject", "image"},
                            f"Outline text and use standalone vector shapes in {name}")
                    for key, val in el.attrib.items():
                        if key.split("}")[-1] == "href":
                            require(val.startswith("#"), f"External SVG resource in {name}")
            elif path.suffix.lower() == ".png":
                png_size(path)
            else:
                require(path.suffix.lower() == ".pdf", f"Expected SVG, PDF or PNG: {name}")
            shutil.copyfile(path, layers / name)
            index.append({"group": n, "name": name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
    return index


def compile_icon(icon, platform, devices, minimum):
    with tempfile.TemporaryDirectory() as tmp:
        info = Path(tmp) / "Info.plist"
        log = execute("xcrun", "actool", icon, "--compile", tmp, "--output-format", "human-readable-text",
                      "--notices", "--warnings", "--platform", platform,
                      *[v for d in devices for v in ("--target-device", d)],
                      "--minimum-deployment-target", minimum, "--app-icon", icon.stem,
                      "--output-partial-info-plist", info)
        car = Path(tmp) / "Assets.car"
        require(car.is_file() and car.stat().st_size > 0, "No compiled Assets.car")
        data = plistlib.loads(info.read_bytes())
        require(icon.stem in json.dumps(data), "No app icon in compiled metadata")
        return {"sdk": platform, "minimum": minimum, "devices": devices,
                "actool": "passed", "diagnostics": [s for s in log.splitlines() if "warning:" in s or "notice:" in s]}


def render(tool, icon, folder, platform, generation, view, size):
    folder.mkdir(parents=True, exist_ok=True)
    dst = folder / f"{view}-{size}.png"
    options = ["--design-generation", generation] if generation != "current" else []
    if view.startswith("Tinted"):
        options.extend(["--tint-color", "0.57", "--tint-strength", "0.75"])
    execute(tool, icon, "--export-image", "--output-file", dst, "--platform", platform,
            "--rendition", view, "--width", size, "--height", size, "--scale", 1, *options)
    require(png_size(dst) == (size, size), f"Incorrect export dimensions: {dst}")
    return dst


def build(args, output):
    platforms = targets(args.targets)
    if args.layers:
        folder = styles.BUILTIN / "_template" if args.no_effects else styles.resolve(args.style)
        material = styles.material(folder)
    common = output / "Common"
    common.mkdir()
    developer = Path(os.environ.get("DEVELOPER_DIR") or execute("xcode-select", "-p"))
    if developer.suffix == ".app":
        developer = developer / "Contents/Developer"
    tool = developer.parent / "Applications/Icon Composer.app/Contents/Executables/ictool"
    require(tool.is_file(), "Select full Xcode with Icon Composer")
    help_text = execute(tool, "--help")
    generations = ["27", "26"] if "--design-generation" in help_text and "27" in help_text else ["current"]
    report = {"xcode": execute("xcodebuild", "-version"), "composer": execute(tool, "--version"),
              "targets": [], "previews": []}
    if args.source:
        require(args.source.is_dir() and args.source.suffix == ".icon", "Expected a .icon directory")
        require(not any(p.is_symlink() for p in args.source.rglob("*")), "Use a self-contained icon")
        require(all(p.name in {"icon.json", "Assets", ".DS_Store"} or p.name.startswith("._")
                    for p in args.source.iterdir()), "Use only icon.json and Assets inside the .icon")
        require(all(p.suffix.lower() in {".svg", ".png", ".pdf"} or p.name == ".DS_Store"
                    for p in (args.source / "Assets").rglob("*")), "Unexpected file in Assets")
    for (platform, sdk), (devices, minimum) in platforms.items():
        icon = output / platform / (args.source.name if args.source else "AppIcon.icon")
        if args.source:
            shutil.copytree(args.source, icon, ignore=shutil.ignore_patterns(".DS_Store", "._*"))
            config = icon / "icon.json"
            doc = json.loads(config.read_text())
            doc["supported-platforms"] = {"circles" if platform == "watchOS" else "squares": [platform]}
            config.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n")
        else:
            report["style"] = None if args.no_effects else folder.name
            compose(args.layers, args.light or material["light"], args.dark or material["dark"],
                    [(platform, sdk)], icon, material)
        if "layers" not in report:
            report["layers"] = inspect(icon, common / "Layers")
        report["targets"].append(compile_icon(icon, sdk, devices, minimum))
        views = ["Default"] if platform == "watchOS" else VIEWS
        size = 1088 if platform == "watchOS" else 1024
        for generation in generations:
            directory = common / "Previews" / platform / generation
            for view in views:
                paths = [render(tool, icon, directory, platform, generation, view, px).relative_to(output).as_posix()
                         for px in (size, 64, 32)]
                report["previews"].extend(paths)
    if args.kit:
        brand.import_assets(args.kit, output)
    if not (common / "icon.png").exists():
        shutil.copyfile(output / report["previews"][0], common / "icon.png")
    title = args.title or icon.stem
    (common / "Handoff.md").write_text(
        f"# {title}\n\n验证目标为 {', '.join(args.targets)}。\n\n"
        f"按平台选用对应目录中的 `{icon.name}`，用 Icon Composer 编辑。在 Xcode 检查目标成员关系并把 App Icon 名称设为 `{icon.stem}`。"
        "同一个目标只加入一份图标源，检查同名旧资产。图层副本见 Layers，材质和外观信息保存在各自的源包内。\n\n"
        "打开根目录 brand.html 比较外观。透明边角来自系统遮罩，着色为示例色。"
        "Validation.json 记录独立资源编译结果，不包含应用归档、设备或商店审核结果。\n")
    brand.finish(output, title, args.brand, report)
    print(json.dumps(report["targets"], ensure_ascii=False), len(report["previews"]), "renders")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--title")
    parser.add_argument("--targets", nargs="+", required=True, metavar="DEVICE=MINIMUM")
    inputs = parser.add_mutually_exclusive_group(required=True)
    inputs.add_argument("--source", type=Path)
    inputs.add_argument("--layers", nargs="+", type=Path, help="Back to front, one group per file")
    style = parser.add_mutually_exclusive_group()
    style.add_argument("--style", help="Style ID for new layers, defaults to the active style")
    style.add_argument("--no-effects", action="store_true", help="Use neutral layers without a style preset")
    parser.add_argument("--light")
    parser.add_argument("--dark")
    parser.add_argument("--kit", type=Path, help="Prepared Common, Web and Android folders")
    parser.add_argument("--brand", type=Path, help="Brand JSON, including named sRGB colors")
    args = parser.parse_args()
    if args.source and (args.style is not None or args.no_effects):
        parser.error("--source preserves existing materials. Use --style or --no-effects with --layers.")
    brand.package(args.output, [args.source, args.kit], lambda root: build(args, root))


if __name__ == "__main__":
    main()
