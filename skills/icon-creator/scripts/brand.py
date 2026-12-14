#!/usr/bin/env python3
"""Build an offline brand guide and platform-specific asset downloads."""
import argparse
import base64
import io
import json
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import tempfile
import xml.etree.ElementTree as ET
import zipfile

SECTIONS = ("iOS", "macOS", "watchOS", "tvOS", "visionOS", "Common", "Web", "Android")
PICTURES = (".png", ".svg", ".webp", ".jpg", ".jpeg", ".avif")
FORMATS = (*PICTURES, ".ico", ".icns", ".webmanifest", ".xml", ".css", ".json", ".pdf", ".md", ".txt", ".ase")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def import_assets(source, output):
    require(source.is_dir() and not source.is_symlink(), "Expected a prepared asset directory")
    for folder in source.iterdir():
        if folder.name == ".DS_Store":
            continue
        require(folder.name in ("Common", "Web", "Android") and folder.is_dir()
                and not folder.is_symlink(), f"Unexpected kit folder: {folder.name}")
        for path in folder.rglob("*"):
            require(not path.is_symlink(), "Do not include symlinks")
            if path.is_dir() or path.name in (".DS_Store", "Thumbs.db") or path.name.startswith("._"):
                continue
            require(path.is_file() and path.suffix.lower() in FORMATS and not path.name.startswith("."),
                    f"Unexpected asset: {path}")
            dst = output / path.relative_to(source)
            require(not dst.exists() and path.name not in {"Validation.json", "Handoff.md", "palette.json"},
                    f"Conflicting asset: {dst}")
            dst.parent.mkdir(parents=True, exist_ok=True)
            if path.suffix.lower() in (".xml", ".svg"):
                ET.parse(path)
            shutil.copyfile(path, dst)


def android_check(folder):
    res = folder / "res"
    require(res.is_dir(), "Android requires res/")
    xmls = list(res.glob("mipmap-anydpi-v*/ic_launcher.xml"))
    require(xmls, "Missing adaptive launcher")
    for path in xmls:
        root = ET.parse(path).getroot()
        require(root.tag == "adaptive-icon" and all(root.find(n) is not None for n in ("background", "foreground")),
                f"Incomplete adaptive icon: {path}")
    sdk = Path(os.getenv("ANDROID_HOME") or os.getenv("ANDROID_SDK_ROOT") or Path.home() / "Library/Android/sdk")
    def newest(pattern):
        return max(sdk.glob(pattern), key=lambda p: tuple(map(int, re.findall(r"\d+", p.parent.name))), default=None)
    tool, jar = newest("build-tools/*/aapt2"), newest("platforms/android-*/android.jar")
    result = {"monochrome": any(ET.parse(p).find("monochrome") is not None for p in xmls),
              "aapt2": "not run"}
    if tool and jar:
        with tempfile.TemporaryDirectory() as work:
            tmp = Path(work)
            manifest = tmp / "AndroidManifest.xml"
            manifest.write_text('<manifest package="design.starriv.icons" xmlns:android="http://schemas.android.com/apk/res/android"><application android:icon="@mipmap/ic_launcher"/></manifest>')
            subprocess.run([tool, "compile", "--dir", res, "-o", tmp / "compiled.zip"], check=True)
            subprocess.run([tool, "link", "-I", jar, "--manifest", manifest, "-o", tmp / "kit.apk",
                            tmp / "compiled.zip"], check=True)
            result.update({"aapt2": "passed", "platform": jar.parent.name})
    return result


def from_icon(output):
    icons = sorted(output.glob("*/*.icon/icon.json"))
    if not icons:
        return []
    colors = []
    def visit(value):
        if isinstance(value, list):
            for v in value:
                visit(v)
        elif isinstance(value, dict) and not value.get("appearance"):
            for v in value.values():
                visit(v)
        elif isinstance(value, str) and value.startswith("srgb:"):
            rgba = [float(n) for n in value[5:].split(",")]
            if len(rgba) >= 3 and all(0 <= n <= 1 for n in rgba[:3]):
                code = "#" + "".join(f"{round(n*255):02X}" for n in rgba[:3])
                if code not in colors:
                    colors.append(code)
    visit(json.loads(icons[0].read_text()))
    return [{"name": f"色样 {i:02}", "hex": c} for i, c in enumerate(colors, 1)]


def metadata(output, title, config):
    brand = json.loads(config.read_text()) if config else {}
    colors = brand.get("colors") or from_icon(output)
    require(colors, "Provide named sRGB colors in --brand")
    for c in colors:
        require(isinstance(c["name"], str) and re.fullmatch("#[a-fA-F0-9]{6}", c["hex"]), "Invalid brand color")
        c["hex"] = c["hex"].upper()
        c["rgb"] = list(bytes.fromhex(c["hex"][1:]))
    accent = brand.get("accent", colors[0]["hex"])
    require(re.fullmatch("#[a-fA-F0-9]{6}", accent), "Invalid accent")
    common = output / "Common"
    common.mkdir(exist_ok=True)
    (common / "palette.json").write_text(json.dumps(colors, ensure_ascii=False, indent=2) + "\n")
    return {"name": title, "accent": accent, "colors": colors, "description": brand.get("description", ""),
            "story": brand.get("story", ""), "motif": brand.get("motif", "orbit"),
            "labels": brand.get("layers", {}), "edition": brand.get("edition", "")}


def bundles(output):
    for section in SECTIONS:
        root = output / section
        if not root.exists():
            continue
        index = {}
        archive = io.BytesIO()
        with zipfile.ZipFile(archive, "w", zipfile.ZIP_STORED) as package:
            for path in sorted(root.rglob("*")):
                if not path.is_file():
                    continue
                name = path.relative_to(output).as_posix()
                package.write(path, name)
                info = package.getinfo(name)
                length, extra = struct.unpack_from("<HH", archive.getbuffer(), info.header_offset + 26)
                index[name] = [info.header_offset + 30 + length + extra, info.file_size]
        if index:
            yield {"name": section, "files": index, "size": archive.tell(),
                   "data": base64.b64encode(archive.getvalue()).decode("ascii")}


def finish(output, title, config, report):
    data = metadata(output, title, config)
    if (output / "Android").exists():
        report["android"] = android_check(output / "Android")
    common = output / "Common"
    report["sections"] = [k for k in SECTIONS if (output / k).is_dir()]
    (common / "Validation.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    data["groups"] = list(bundles(output))
    require(any(name.lower().endswith(PICTURES) for group in data["groups"] for name in group["files"]),
            "No preview images")
    raw = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    template = Path(__file__).resolve().parents[1] / "assets" / "brand.html"
    require(template.read_text().count("%%DATA%%") == 1, "Invalid HTML template")
    (output / "brand.html").write_text(template.read_text().replace("%%DATA%%", raw))


def package(dest, sources, builder):
    dest = dest.resolve()
    archive = dest.parent / (dest.name + ".zip")
    require(not dest.exists() and not archive.exists(), "Use a new output name")
    for source in sources:
        if source:
            require(source.resolve() not in dest.parents, "Choose output outside the input")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as stage:
        output = Path(stage) / dest.name
        output.mkdir()
        builder(output)
        require(list(output.rglob("*.html")) == [output / "brand.html"], "Expected a single brand.html")
        zipped = Path(stage) / archive.name
        with zipfile.ZipFile(zipped, "x", zipfile.ZIP_DEFLATED) as z:
            for path in sorted(output.rglob("*")):
                if path.is_file():
                    z.write(path, path.relative_to(stage))
        with zipfile.ZipFile(zipped) as z:
            require(z.testzip() is None, "Corrupt archive")
        output.rename(dest)
        zipped.rename(archive)
    print(dest / "brand.html", archive, sep="\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--kit", type=Path, required=True)
    parser.add_argument("--brand", type=Path, required=True)
    parser.add_argument("--title", required=True)
    args = parser.parse_args()
    def create(root):
        import_assets(args.kit, root)
        finish(root, args.title, args.brand, {})
    package(args.output, [args.kit], create)
