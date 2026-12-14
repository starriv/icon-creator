# 3D Glassmorphism Icons（立体彩色玻璃拟物图标）

默认风格融合 Apple Liquid Glass 的通透感、光学玻璃折射和极简工业设计。以下模板根据 starriv.com 的六枚图标整理，适用于新图标设计与风格改版。

## 默认设计提示词

```text
为【产品】设计一枚 3D Glassmorphism Icons 风格的立体彩色玻璃拟物图标，融合 Apple Liquid Glass 的通透感、光学玻璃折射和极简工业设计。

用【主色】的光学玻璃塑造【主体轮廓】，保留【关键识别特征】。正面宽而干净，侧面有厚度，圆润的抛光倒角沿轮廓连续转折。薄处透光，厚处聚色，边缘出现克制的折射与焦散高光。需要辅助符号时，用略微浮起的乳白色半透明玻璃。去掉无关装饰，让主体在 64 px 下仍清晰可辨。
```

```text
Design an icon for [product] in the 3D Glassmorphism Icons style. Combine the translucency of Apple Liquid Glass, the refraction of optical glass, and minimalist industrial design.

Sculpt [silhouette] from [color] optical glass, preserving [defining feature]. Keep the front face broad and clean, with substantial depth and continuous polished bevels. Let thin areas transmit light and thick edges concentrate color. Keep refraction and caustic highlights subtle. Use slightly raised, translucent milk glass for a secondary symbol if needed. Remove unrelated details. The silhouette must remain recognizable at 64 px.
```

填入主体后按用途补充交付要求。Apple 图标按技能的 Apple 分层指南拆分形体，在 Icon Composer 设置材质。Android 图标分离背景、前景与单色轮廓。独立网页插图可直接用下方完整版。用户指定风格时，以用户要求为准。

## 平台适配

- Apple 分层图标用形体叠合和明度差表现厚度，材质交给 Icon Composer。新图层初始值来自 [apple.json](apple.json)。保留正视构图，不把网页插图的倾角、占比或悬浮影烘焙进图层。
- Android 在前景中用简洁的透光色阶和亮边表现玻璃，单色层靠轮廓和负空间保留识别特征。
- 网页插图系列统一倒角厚度、左上柔光、轻微左倾、视觉大小和短投影。只有棱镜类主体默认使用多色光谱。

## 独立网页插图

每次只生成一枚图标。复制中文或英文模板，把方括号替换为一条主体描述。支持参考图时，从本文同目录选一枚最接近的图标，附上这句指令。

> 请沿用参考图的玻璃厚度、倒角、高光、透视、投影和画面占比。主体轮廓与颜色以本次文字描述为准。

| 需要的造型 | 参考图 |
|---|---|
| 字母、厚实的单体标志 | [Vicu](vicu.webp) |
| 镂空、几何棱镜与光谱 | [Prismix](prismix.webp) |
| 多个柱体和前景符号 | [什么值得买](worth-buy-stocks.webp) |
| 对称外形、嵌入式符号 | [PrivacyProbe](privacy-probe.webp) |
| 圆润曲面、乳白色浮雕 | [CloudShuttle](cloudshuttle.webp) |
| 折叠层次、微小点缀 | [Cloudflare Mail](cloudflare-mail-assistant.webp) |

### 中文模板

```text
为极简个人作品集设计一枚独立的立体彩色玻璃拟物图标（3D Glassmorphism Icons），融合 Apple Liquid Glass 的通透感、光学玻璃折射和极简工业设计。

主体为【主体轮廓、主色、一个可选的识别细节】。

把主体做成一件可以拿在手里的小型玻璃雕塑。用一个大胆、简洁、饱满的轮廓传达含义，缩小到 64 像素仍能一眼认出。正面宽而平滑，侧面有明显厚度，所有边缘做连续圆润的抛光倒角。主体内部清透，保留足够的色彩密度。薄处透亮，厚处颜色更深，边缘带少量折射和明亮的焦散光。让高光顺着轮廓走，保持正面干净。若有辅助符号，用温润的乳白色半透明玻璃，略微浮起。

接近正视的三分之四视角，从略高处看，露出少量顶部和左侧厚度，弱透视，整体轻微向左倾斜约 5°。左上方一盏大型柔光箱，右后方一条细窄的轮廓光。正面有一两道柔和的弧形反光，边缘有细亮的白色高光。主体略微悬浮，正下方只有一小片与主色呼应的柔和椭圆投影，向外渐隐至完全透明。

1:1 方形画布，单个主体视觉居中，最长边约占画布的 75% 至 80%。四周均匀留白，完整保留投影。输出 1024 × 1024 透明背景 PNG，带真实 Alpha 通道。只输出图标本体及投影。

不要圆角方形底板、背景色块、白底、棋盘格、地平线、环境场景、额外文字、水印、黑色描边、满屏彩虹、夸张光晕、镜头光斑或多余装饰。除非主体明确要求字母，否则不要加入任何字母或数字。
```

### English template

```text
Create one standalone icon for a minimalist personal portfolio in the 3D Glassmorphism Icons style. Combine Apple Liquid Glass translucency, optical glass refraction, and minimalist industrial design.

Subject: [silhouette, dominant color, and one optional identifying detail].

Sculpt the subject as a small, tangible object made of polished, tinted optical glass. Give it a bold, compact silhouette that reads instantly at 64 px. Use a broad, smooth front face, substantial depth and continuous rounded bevels. Keep the central face clean and luminous. Thin areas transmit light, thicker edges concentrate the color. Add subtle internal refraction, restrained caustics and crisp white highlights that follow the contours. If the design includes a secondary symbol, give it a slightly raised, frosted milk-glass finish.

Use a near-frontal three-quarter view, slightly from above, revealing a little of the top and left side. Minimal perspective distortion, about 5 degrees of counterclockwise tilt. Light with a large softbox above left and a thin rim light behind right. Place one or two broad curved reflections across the face. Float the object just above a small, soft elliptical shadow tinted by the glass, fading to full transparency.

Square 1:1 canvas, optically centered. The longest dimension of the object fills 75–80% of the frame. Keep the silhouette and shadow fully inside the frame. Deliver a 1024 × 1024 PNG with true alpha transparency.

No rounded-square app tile, backdrop, white background, checkerboard, horizon, scenery, watermark, dark outlines, excessive dispersion, heavy bloom, lens flares or stray decorations. No typography unless a specific letter is explicitly requested as the subject.
```

## 六枚现有图标的主体描述

### Vicu · 琥珀金

一个粗壮、对称的大写字母 V，两臂由一整块蜂蜜金色玻璃弯折而成。两端宽厚圆润，底部收成圆角。正面透出明亮的金黄色，侧面从琥珀橙渐深至焦糖色，底部聚集一小束暖金色折射光。只出现 V。

![Vicu](vicu.webp)

### Prismix · 彩虹棱镜

一枚中空的等边三角形光学棱镜，三条宽厚的玻璃棱边首尾相接，中央镂空且完全透明。以蓝紫色为主，左下角折射出冰蓝色，右侧过渡到粉橘和淡金色。彩色光谱集中在棱边内部，三角形轮廓清晰连贯。

![Prismix](prismix.webp)

### 什么值得买 · 祖母绿

三根祖母绿色透明玻璃柱从左向右依次升高，顶部和边角圆润，底部透出少量青柠色。一支连续的乳白玻璃折线箭头从左下方横跨柱体正面，经过一次短暂回落后指向右上方。省略坐标轴、刻度和数字。

![什么值得买](worth-buy-stocks.webp)

### PrivacyProbe · 紫水晶

一枚紫水晶色的厚玻璃盾牌，上缘中央微微隆起，两侧圆润对称，下方收成圆角尖端。外圈有一道厚实的深紫色抛光斜面。正面中央嵌入一个银白色磨砂钥匙孔，上圆下窄，边沿带细亮反光。

![PrivacyProbe](privacy-probe.webp)

### CloudShuttle · 冰川蓝

一朵由连续圆弧组成的饱满蓝色玻璃云，中央云峰最高，底边平缓。顶部呈宝石蓝，底部折射出明亮的青蓝色。正面中央浮起一枚乳白色向上箭头，箭杆短粗，箭头与箭杆连成一体。

![CloudShuttle](cloudshuttle.webp)

### Cloudflare Mail · 玫瑰粉

一封横向、圆角的玫瑰粉色玻璃信封。清晰的 V 形翻盖与下方两条斜向折边形成前后层次，边缘从覆盆子红过渡至暖珊瑚色。右上角悬一颗很小的金色四角星，作为唯一装饰。

![Cloudflare Mail](cloudflare-mail-assistant.webp)

## 独立网页插图检查

- 在 64 像素下查看，轮廓和识别符号都应清楚。
- 在浅色和深色底上各看一遍，边缘应干净，镂空和投影应自然透出底色。
- 与现有图标并排检查视觉大小、倾斜方向、倒角厚度和投影高度。优先调整这些参数来统一系列。
- 保留透明 PNG 母版。用于当前网站时导出 512 × 512 透明 WebP，卡片底色交给 CSS。
