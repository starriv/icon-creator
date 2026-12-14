# 图标风格

每种风格拥有独立目录，包含 `STYLE.md`、可选的 `apple.json` 和参考图。内置 [3D Glassmorphism Icons](3d-glassmorphism/STYLE.md) 为初始默认风格。

## 在 Codex 中调校

| 操作 | 示例 |
| --- | --- |
| 本次指定 | `$icon-creator 用低饱和剪纸风格设计日历图标，仅用于本次。` |
| 新建 | `$icon-creator 根据这组参考图创建 paper-cut 风格，提炼形体、纸张纹理、配色与阴影规则。` |
| 基于现有风格另存 | `$icon-creator 从 3d-glassmorphism 复制出 frosted，降低透明度，改用磨砂表面。` |
| 调校 | `$icon-creator 调整 paper-cut，保留三层纸张，缩短投影，去掉描边。保存并用同一主体预览。` |
| 单次使用 | `$icon-creator 用 paper-cut 为当前项目设计图标。` |
| 切换默认 | `$icon-creator 将 paper-cut 设为默认风格。` |
| 恢复内置 | `$icon-creator 将 3d-glassmorphism 设为默认风格。` |

## 文件与命令

在技能目录运行 [styles.py](../scripts/styles.py)。内置风格位于技能的 `styles/`，用户风格位于 `~/.config/icon-creator/styles/`。已设置 `XDG_CONFIG_HOME` 时用它替代 `~/.config`。用户目录的 `default.txt` 优先于内置 [default.txt](default.txt)。单次选择不更改这两个文件。

```bash
python3 -B scripts/styles.py list
python3 -B scripts/styles.py show
python3 -B scripts/styles.py show 3d-glassmorphism
python3 -B scripts/styles.py create paper-cut
python3 -B scripts/styles.py create frosted --from 3d-glassmorphism
```

1. ID 使用小写英文字母、数字和连字符。创建时从[空白模板](_template/STYLE.md)开始，或用 `--from` 复制整套风格。不要覆盖内置文件或重用已存在的 ID。只要求临时效果时无需创建。
2. 编写或修改命令返回的 `STYLE.md`，写清构图、材质、配色、光照、排除项、提示词和各平台适配。保留可替换的产品与主体占位符。将获准保存的参考图放在该目录，以相对路径引用。只借鉴视觉特征，不写入项目机密。调整已有风格时同步修订冲突的规则和示例。
3. 检查 [apple.json](_template/apple.json)。`glass` 和 `specular` 为布尔值，`shadowOpacity` 为 0 到 1 的数值。`light` 和 `dark` 各用一个或两个逗号分隔的 `#RRGGBB`。未配置的项使用中性模板。此文件只为 [Apple 新图层](../references/apple.md) 提供初始参数，不改变已有源包。
4. 用同一主体比较调校前后的轮廓、材质、色值和 64 px 下的识别度。只需编写规范时检查规则和引用，不额外出图。完成后用 `show <id>` 复核。只有用户要求持久切换时才执行 `default <id>`。

```bash
python3 -B scripts/styles.py default paper-cut
python3 -B scripts/styles.py default
python3 -B scripts/styles.py default 3d-glassmorphism
```

`create` 负责复制文件，视觉规则由用户或 Codex 填写。`show` 不带 ID 时显示当前默认提示词。`list` 用星号标记默认风格。
