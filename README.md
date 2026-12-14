![Icon Creator · Starriv 为 Codex 制作的跨平台图标设计技能，展示 Mesa 和 WhereMyCar](docs/images/hero.webp)

# Icon Creator

**给 Codex 一句产品描述，拿到一套能放进工程的图标，和一张可以直接分享的品牌页。**

`$starriv-icons` 会从项目里找出最值得保留的图形特征，设计可编辑的 Apple 分层图标，制作 Web 和 Android 素材，再把外观、图层、色卡和下载入口装进一个离线文件 **`brand.html`**。

[下载 Mesa 品牌页](https://github.com/starriv/icon-creator/raw/refs/heads/main/examples/Mesa/Mesa-Brand.zip)　·　[下载 WhereMyCar 品牌页](https://github.com/starriv/icon-creator/raw/refs/heads/main/examples/WhereMyCar/WhereMyCar-Brand.zip)　·　[安装到 Codex](#安装到-codex)

两个样例都可以直接体验。解压后用浏览器打开 `brand.html`，无需安装技能或启动服务器。

## Mesa · 把收益曲线折成一个 M

> 用 $starriv-icons 为 Mesa 做一套图标。把字母 M 和期权收益曲线放进同一个轮廓，用一枚金色圆点标出价格。保留蓝色基调，别放坐标轴和数字。

两段平顶折线组成山脊。把左侧的青色折面单独点亮，就能看出它怎样与背面的紫色山谷接在一起。最小的金色圆点独占一层，后续可以在 Icon Composer 里单独调整。

[![Mesa 品牌页节选，五个独立图层与六张可复制的品牌色卡](docs/images/Mesa.webp)](https://github.com/starriv/icon-creator/raw/refs/heads/main/examples/Mesa/Mesa-Brand.zip)

**试试看**　打开「标志构成」，依次点选「山谷」和「价格点」。在「品牌色」切到 RGB，点一下日光金，复制 `rgb(255, 232, 121)`。

[下载离线样例](https://github.com/starriv/icon-creator/raw/refs/heads/main/examples/Mesa/Mesa-Brand.zip)　·　[查看分层源文件](examples/Mesa/AppIcon.icon)　·　[查看色卡配置](examples/Mesa/brand.json)

## WhereMyCar · 取景框里，才是我的车位

> 用 $starriv-icons 优化这个找车 App 的图标。一定保留四角取景框，让人先想到拍下车位。定位针收小一点，中央的 P 在 32 px 下也要能看清。

取景框、定位针和停车标记各占一层。轮廓里的空隙让三个符号在深色、透明和单色外观下仍能分开。切到 Android 的圆形遮罩，还能检查四角有没有被裁掉。

[![WhereMyCar 品牌页节选，六种 Apple 外观、Web 图标和 Android 遮罩示意](docs/images/WhereMyCar.webp)](https://github.com/starriv/icon-creator/raw/refs/heads/main/examples/WhereMyCar/WhereMyCar-Brand.zip)

**试试看**　选中 macOS 和 32 px，对比默认与深色着色。点开任一图标可以下载对应尺寸的原图。想继续编辑，就在「品牌素材」里单独下载 macOS 包。

[下载离线样例](https://github.com/starriv/icon-creator/raw/refs/heads/main/examples/WhereMyCar/WhereMyCar-Brand.zip)　·　[查看取景框矢量图](examples/WhereMyCar/AppIcon.icon/Assets/03-Viewfinder.svg)　·　[查看 Android 资源](examples/WhereMyCar/kit/Android/res)

## 安装到 Codex

把这句话发给 Codex。

```text
请用 $skill-installer 安装 https://github.com/starriv/icon-creator/tree/main/skills/starriv-icons
```

安装后重新打开 Codex，在项目里试一次。仓库名是 **Icon Creator**，调用名是 **`$starriv-icons`**。

```text
用 $starriv-icons 为当前项目设计一套跨平台图标。
先读 README 和现有图标，保留最有辨识度的轮廓。
给我一页能离线分享的 brand.html 和完整素材包，暂时不要替换项目里的文件。
```

已经有图标了？也可以缩小任务范围。

- **只做 Apple**　`用 $starriv-icons 把现有 SVG 拆成可编辑的 iOS 和 macOS 分层图标，检查小尺寸和透明外观。`
- **只做网站**　`用 $starriv-icons 为项目主页画一枚透明背景的玻璃图标，保留原标志的负空间。`
- **只整理素材**　`用 $starriv-icons 整理现有图标，保留原设计，合并为一个品牌页，按平台提供下载。`

## 拿到文件，直接挑需要的部分

| 位置 | 用途 |
| --- | --- |
| `brand.html` | 离线浏览全部效果、逐层查看、复制色值、下载各组 ZIP |
| `iOS/` | iPhone 和 iPad 共用的原生 `.icon` 包 |
| `macOS/` | 单独配置并验证的 Mac `.icon` 包 |
| `Common/` | 独立图层、预览 PNG、色卡 JSON、接入说明及验证记录 |
| `Web/` | favicon 和站点需要的图片 |
| `Android/res/` | 自适应图标的前景、背景、单色层和启动图标入口 |

按需交付，指定平台时会省略其他平台。完整导出会在目录旁生成整套 ZIP。**分享品牌页也会分享嵌入的源文件**，对外发送前请确认素材可以公开。

<details>
<summary><strong>在本地重新生成样例</strong></summary>

在仓库根目录运行。脚本使用 Python 3 标准库。Apple 的导出和资源编译需要装有完整 Xcode 和 Icon Composer 的 Mac。Android 校验需要安装 Android SDK 的 Build Tools 和平台包，并设置 `ANDROID_HOME` 或 `ANDROID_SDK_ROOT`。

```bash
APP=Mesa
ART="examples/$APP"
python3 -B skills/starriv-icons/scripts/apple_icon.py "out/$APP" \
  --title "$APP" --source "$ART/AppIcon.icon" \
  --targets iphone=26.0 ipad=26.0 mac=14.0 \
  --brand "$ART/brand.json" --kit "$ART/kit"
```

换成 `APP=WhereMyCar` 即可重建另一个样例。重复运行请指定新的输出目录。技能负责从简报设计和准备素材，脚本负责打包已有素材、渲染和检查。

没有 Xcode 时，可以单独试用通用、Web 和 Android 素材的打包流程。

```bash
python3 -B skills/starriv-icons/scripts/brand.py out/Mesa-Web \
  --title Mesa --kit examples/Mesa/kit --brand examples/Mesa/brand.json
```

</details>

<details>
<summary><strong>样例中的 72 张预览从哪里来？</strong></summary>

每套样例均由 Icon Composer 导出，覆盖 iOS 和 macOS 两个平台、26 和 27 两代设计、六种外观，以及 1024、64、32 px 三种尺寸。着色使用示例颜色，Android 的圆形和圆角方形展示为遮罩示意。

两套样例都通过 Xcode 27.2 的 `actool` 资源编译及 Android `aapt2` 编译与链接。验证范围限于图标资源。应用归档、真机显示和商店审核需要在接入项目后另行确认。具体结果见每套通用包内的 `Validation.json`。

</details>

[技能说明](skills/starriv-icons/SKILL.md)　·　[品牌页制作指南](skills/starriv-icons/references/brand.md)　·　[Apple 分层指南](skills/starriv-icons/references/apple.md)　·　[玻璃图标提示词](skills/starriv-icons/references/prompts.md)
