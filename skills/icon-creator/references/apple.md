# Apple 分层 App 图标

## 交付范围

以用户指定的平台和用途为先。项目已知时只读检查 Target、最低部署版本、设备族、App Icon 名称、现有 .icon 或 .xcassets、品牌规范和旧图标。若只说「苹果图标」且没有项目线索，先按 iPhone 和 iPad 做一套共享设计，说明假设。无法确定最低版本时用工具支持的版本试编译并明确测试条件。不要把本机 SDK 版本当作项目最低版本。

目标是让用户拿到可继续编辑、可随应用构建的文件。按 [品牌交付指南](brand.md) 在独立目录制作，提供品牌页、完整 ZIP 和各平台源文件的路径。不要覆盖现有图标、加入 Xcode 工程或上传商店，除非用户另外要求。只要提示词时，给出设计简报和逐层描述即可。

## 视觉设计

1. 先以一句话定义记忆点，确定主轮廓、品牌色和必要符号。优先原创的饱满几何形状和有意义的叠合。新设计依据[当前风格](../styles/README.md)确定形体、材质和配色。保留有识别度的标志，去掉说明文字、细线、设备仿制、界面截图和无关装饰。字母是标志的一部分时转轮廓。
2. 用 [Apple Design Resources](https://developer.apple.com/design/resources/) 对应平台模板和网格做光学居中。用完整画布，边缘保持方角。背景满版且不透明，前景外部留透明区域，避免白边、羽化、二次圆角或预裁圆形。用 sRGB，按项目需要使用支持的平台色域。不要把网页模式的倾斜、悬浮影和占比硬套过来。
3. 将背景、主形、独立符号或叠片按真实空间关系拆开。每层能独立调色、移动或隐藏，被遮挡部分保留完整形状。用同一坐标系，文件按从后到前编号。优先用带明确画布尺寸和 viewBox 的独立 SVG，填充路径、扩展描边、文字转曲，避免外部依赖。复杂纹理可用独立无损透明 PNG。需要绘制概念或栅格前景时调用图像生成工具。几何标志直接制作原生矢量源。禁止将一张效果图重复、裁条或嵌入 SVG 充当分层素材。
4. 在 Icon Composer 定义背景颜色或渐变。将前景按材质和遮挡关系组织为 1 至 4 组，一组可有多个元素。高光、折射、模糊、透明度和层间阴影优先在编辑器中设置，避免烘焙网页渲染效果。只在有助于区分前后关系时加入效果。
5. 保持 Default、Dark、Mono 的核心轮廓和位置一致。暗色降低刺眼亮度，单色使用明度与负空间区分前后，检查浅深两种 Clear 和 Tinted。允许系统推导合适的外观，必要时给背景和前景设置单独外观覆盖。不要把六张效果图当成六个替代图标。27 代的内外高光、折射等在 26 代效果不同，不能只靠折射传达含义。

## 平台和交付文件

| 目标 | 制作画布及原生来源 | 验收重点 |
|---|---|---|
| iOS、iPadOS、macOS | 1024 × 1024，Icon Composer 的 .icon 包 | 默认、深色、浅透明、深透明、浅着色、深着色。iPhone、iPad 可共用 iOS 外观。Mac 另验系统遮罩与视觉大小 |
| watchOS | 1088 × 1088，.icon 中启用手表平台 | 单一默认外观，检查圆形遮罩、居中和边距，避免纯黑背景。共享源图时验证圆形构图，必要时单独调整手表变体 |
| visionOS | 1024 × 1024，Xcode .xcassets 的 .solidimagestack | 不透明背景加一至两层前景，圆形裁切、系统阴影和立体扩展。背景避免凹洞错觉 |
| tvOS | 800 × 480 布局，Xcode .brandassets 中的 .imagestack | 总计 2 至 5 层，按当前 Xcode 槽位输出所需大小和倍率，包括商店大图。检查焦点视差、裁切和底层出血 |

tvOS、visionOS 单独使用目标工程或所安装 Xcode 的原生资源目录模板，填好各层和 Contents.json 引用。用 xcrun actool 对完整 .xcassets 分别指定 appletvos/tv 或 xros/vision、实际图标名称和部署版本验证，检查结果和诊断。输出完整目录、可编辑图层、必要倍率 PNG、合成预览、接入说明与验证报告并压缩。Top Shelf 等非图标资源保留项目原值，不擅自扩展需求。以下脚本只负责 Icon Composer 平台。

## 制作与自动验证

在技能根目录运行 [apple_icon.py](../scripts/apple_icon.py)。路径相对于技能而非用户项目。需要 Python 3、macOS、完整 Xcode 与内置 Icon Composer。先检查 xcodebuild -version、xcode-select -p 和 Icon Composer.app/Contents/Executables/ictool 的 --help。本机验证基线为 Xcode 27.2。Xcode 自带的 xcrun ictool 与上述渲染工具接口不同。

示例中的目录、图层名称、背景色和部署版本都按当前项目替换。以下是两种可选输入。

```bash
python3 scripts/apple_icon.py "$OUT/Project-Apple-v1" \
  --title "Project" --targets iphone=26.0 ipad=26.0 \
  --light '#F8FAFF,#D7E6FC' --dark '#24324A,#0B1122' \
  --brand "$ART/brand.json" \
  --layers "$ART/01-Body.svg" "$ART/02-Mark.svg"

python3 scripts/apple_icon.py "$OUT/Project-Apple-v2" \
  --title "Project" --targets iphone=26.0 mac=26.0 watch=26.0 \
  --brand "$ART/brand.json" --source "$ART/AppIcon.icon"
```

- 新建图层时默认读取当前风格的 apple.json。临时点名已保存风格时传 `--style <id>`。未保存的自定义风格可用 `--no-effects` 从无玻璃、无高光、零投影的中性配置开始，按简报调整材质。明确传入的 --light 和 --dark 优先。风格参数只影响图层初始材质与背景，图形仍需按风格设计。--source 保留已有材质，不与 --style 或 --no-effects 混用。
- 新建使用 --layers，按从后到前列出前景，生成一层一组的初稿。--light 与 --dark 接受一个色值或上下两个色值。脚本按本机 Icon Composer 的前后顺序写入。需要共组、渐变、不同平台几何或外观专属配色时，编辑副本的 .icon 后用 --source 重建到新目录，保留包名和源设置。确认 Document 勾选与目标平台一致。现有项目优先用副本保留定制。icon.json 是工具格式，遇到新版本先用该版本存出的文件核对。
- --targets 使用明确的设备与最低部署版本。只传实际目标；共享 iOS 的 iPhone 和 iPad 使用相同最低版本。脚本不启动模拟器。调用本机 Icon Composer 导出完整尺寸和 64、32 像素的单独预览。工具支持时对照 27 与 26 代，否则只验当前渲染。着色预览采用示例色，不限制用户的系统颜色。
- 脚本检查图层引用、外部链接、PNG 尺寸和资源编译结果，按每个目标分别配置平台并独立编译。iOS/、macOS/、watchOS/ 各自只放原生 .icon 包（icon.json 和 Assets）。独立图层 Layers、预览 Previews、Validation.json 和 Handoff.md 归入 Common/。品牌页为根目录 brand.html，另在输出目录旁生成完整 ZIP。重新编辑以 .icon 为准。只有 .icon 需要加入相应 target。预览 PNG 可能带系统圆角和透明边缘，仅用于展示。
- 交付前打开 brand.html 查看真实预览，检查每个核心符号在所有外观和小尺寸下都可见，尤其注意上层遮挡、单色融合、边缘裁切、画面失衡和高光过度。对照浅深背景，检查实际分层及编译诊断。需要时在源包中修正、重新导出验证。对 ZIP 做解压测试。回复展示预览并链接 ZIP 和源包，写清已验证的平台、版本、未验证项。
- 使用 App Icon 名称关联目标，检查同名资源冲突。.icon 会优先用于对应目标，Xcode 可向旧系统生成兼容图。只有用户需要保留既有旧版外观或项目要求传统资源时，才额外交付独立的 AppIcon.appiconset，按目标 Xcode 槽位提供对应的未裁切图和 Contents.json。不要将同名两套同时编入同一目标。商店图标随应用构建提交。
- 若渲染工具、SDK 或图层格式不兼容，先检查工具路径和当前文档，保留能制作的真实源文件并说明缺失内容。不要把合成示意图称为系统渲染，也不要把资源编译通过说成应用归档成功、设备验证或商店审核通过。

## Apple 官方依据

2026-12-14 核对。用户要求最新规范、目标系统改变或工具行为不同时重新查阅。

- [Human Interface Guidelines · App icons](https://developer.apple.com/design/human-interface-guidelines/app-icons) 涵盖造型、平台差异、颜色和遮罩。
- [Icon Composer](https://developer.apple.com/icon-composer/) 与 [Xcode 制作分层图标](https://developer.apple.com/documentation/xcode/creating-your-app-icon-using-icon-composer) 说明图层、外观、材质和工程接入。
- [使用 Asset Catalog 配置图标](https://developer.apple.com/documentation/xcode/configuring-your-app-icon) 与 [App Store Connect 图标说明](https://developer.apple.com/help/app-store-connect/manage-app-information/add-an-app-icon/) 用于核对资源目录和提交方式。
