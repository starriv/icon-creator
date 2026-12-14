# 品牌页与图标交付

## 一套设计，一个入口

需要新设计时，先按[所选风格](../styles/README.md)的提示词 确定主体和材质。从项目、用户简报、旧版图标提取产品用途、标志轮廓和必须保留的细节。若已有设计，优先复用真实矢量、图层及配色。检查变小、变暗或转为单色后最重要的特征是否仍然成立。只整理包装时保持图案不变。

全套交付默认采用以下结构。用户只要某个平台时只生成对应目录、Common 和品牌页。单张插图、纯提示词和单次看图按用户要求交付。只在输出目录旁保留完整 ZIP，整个包中只允许一份 HTML，不另建 showcase、preview 或 index 页面。

```text
Project/
├── brand.html
├── iOS/AppIcon.icon/
├── macOS/AppIcon.icon/
├── Common/
│   ├── icon.png
│   ├── Layers/
│   ├── Previews/
│   ├── Android.png
│   ├── Monochrome.png
│   ├── palette.json
│   ├── Handoff.md
│   └── Validation.json
├── Web/
│   └── favicon.svg
└── Android/res/
    ├── drawable/
    └── mipmap-anydpi-v26/
```

- **Apple** 先按 [Apple 指南](apple.md) 准备输入。使用项目的图标名称。iPhone、iPad 共用 iOS 包，Mac 单独一份。工程目录只放 Xcode 原生资源，禁止混入演示图、脚本、说明、编译中间文件和通用格式。按需启用其他 Apple 平台。
- **通用** 放独立图层、各外观预览、色卡和校验记录。按需加入 SVG 母版、印刷图、ICO 或 ICNS。使用 Apple 脚本时自动生成示例树中的通用文件，Android 示意图除外。展示图层时按从后到前的文件名编号。PDF 图层额外提供可显示的 PNG 副本。
- **Web** 交付能独立加载的 favicon.svg，按站点用途补 WebP、PNG、触屏图标等。检查深浅背景和 16、32 px 的辨识度。勿把位图简单嵌入 SVG。
- **Android** 根据同一轮廓单独制作 [自适应图标](https://developer.android.com/develop/ui/views/launch/icon_design_adaptive)，包含前景、背景和单色层。使用 108 dp 画布，关键细节留在中央 66 dp 安全区。提供 res/mipmap-anydpi-v26/ic_launcher.xml 和配套 drawable。按项目需求提供 round 入口、低于 API 26 的密度资源或独立商店图。用未预裁切的真实前景、背景合成 Common/Android.png，再用单色层制作 Common/Monochrome.png。页面施加的形状遮罩只作示意。

## 准备打包

在独立工作区准备输入。把准备好的 Common、Web、Android 目录放进名为 kit 的文件夹，勿传整个工程。只放允许分享的图标资产，排除密钥、用户数据、无关源码、隐藏文件、软链接和外部依赖。脚本会将这些文件嵌入 HTML，单独转发页面也会分享其中所有源文件。

在 kit 之外写 brand.json。用源文件中实际的 sRGB 色值，为每种颜色写短名称和用途。优先选 4 至 6 个代表色。主标题用产品名，副标题写一句具体的产品或图形特征，构成说明解释轮廓与功能的关系。不要堆砌口号。motif 可用 ridge（折线）或 orbit（同心圆），layers 的键对应图层文件名去掉扩展名。以下仅示意字段。

```json
{
  "edition": "1.0",
  "description": "拍下车位，记住停车的位置。",
  "story": "取景框呼应拍照，定位针标出车位。白色 P 在小尺寸下仍然清晰。",
  "motif": "orbit",
  "accent": "#0638F5",
  "colors": [
    {"name": "定位蓝", "hex": "#0638F5", "role": "主标识"},
    {"name": "天空蓝", "hex": "#0DB5FF", "role": "定位针高光"},
    {"name": "纯白", "hex": "#FFFFFF", "role": "停车标记"}
  ],
  "layers": {"01-Pin": "定位针", "02-Parking": "停车标记", "03-Viewfinder": "取景框"}
}
```

在技能目录运行。ART 是输入目录，OUT 为独立输出位置。改用真实项目名、实际目标及最低系统版本。已有 .icon 时运行第一条，也可按 Apple 指南换成 --layers。只做 Apple 时省略 --kit。完全不涉及 Apple 时运行第二条，并在 kit/Common 提供主图 icon.png 或在 Web 提供可预览图片。

```bash
python3 -B scripts/apple_icon.py "$OUT/Project" --title Project \
  --source "$ART/AppIcon.icon" --targets iphone=26.0 ipad=26.0 mac=14.0 \
  --brand "$ART/brand.json" --kit "$ART/kit"

python3 -B scripts/brand.py "$OUT/Project-Web" --title Project \
  --brand "$ART/brand.json" --kit "$ART/kit"
```

[品牌页模板](../assets/brand.html) 由脚本填入数据。每个项目应有自己的文案、图形、图层标签及色卡。避免手改已生成的页面，调整输入或模板后重新打包。脚本不会自动设计缺失的平台素材。

## 验收

1. 用浏览器单独打开 brand.html，断网检查首屏、所有平台和外观、缩放查看、分层切换、HEX/RGB 复制、色卡 JSON 和每个分组下载。检查 320、390 px 及桌面视口有无截字、横向滚动或破图。无数据的区块应自动隐藏。
2. 检查 Apple 平台各自的 actool 结果、实际导出尺寸、遮罩和小图可读性。Android 设置 ANDROID_HOME 或 ANDROID_SDK_ROOT 指向含 build-tools 与平台 SDK 的目录，确认 Validation.json 中的 aapt2 结果。跳过或失败时明确说明。编译资源不能代替应用或设备验证。
3. 解压测试 ZIP，确认只有一份 brand.html，工程素材和预览严格分离。回复给出品牌页、完整包、已验证范围与任何限制。不要擅自替换工程或发布。
