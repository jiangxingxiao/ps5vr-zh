# PS5VR 全面汉化统一术语表（v1.4.13 权威版）

> [!IMPORTANT]
> 本文件是 **PS5VR v1.4.13 全面汉化项目** 的唯一权威术语标准。所有翻译、润色与审核 Agent 在处理 C++ 界面源码（`app/src/`）、手机端网页（`vr_net_phone*.cpp`）、用户手册（`docs/user-guide/`）、`README.md` 与 `mkdocs.yml` 时，**必须严格遵守本表**，不得擅自更改或混用近义译名。
>
> - **目标语言**：简体中文（`zh-CN`）
> - **源仓库**：`/vol1/antigravity/workspace/ps5vr-zh`（v1.4.13）
> - **核心原则**：准确还原原意、适配 VR 面板宽度、保留全部技术专有名词与代码契约、全仓术语零漂移

---

## 1. 品牌与专有名词（保留英文原文，不翻译）

以下品牌、平台、协议、编码格式、硬件名称与项目标识一律**保留英文原样及官方大小写**，不音译、不意译、不缩写篡改。

### 1.1 项目、平台、硬件与工具

| 英文原文 | 规范写法 | 说明 |
|---|---|---|
| PS5VR | `PS5VR` | 本项目名称，严禁写作 `PS5 VR` 或 `ps5vr`（文件路径除外） |
| PS5 / PlayStation 5 | `PS5` / `PlayStation 5` | 视原文保留对应写法 |
| PS VR2 / PlayStation VR2 | `PS VR2` / `PlayStation VR2` | 注意 `PS` 与 `VR2` 之间有空格 |
| Sense | `Sense` | 首次在文档解释时可写“PS VR2 Sense 控制器”，按钮标签简写 `Sense 控制器` |
| DualSense | `DualSense` | PS5 手柄名称 |
| ShadowMount+ | `ShadowMount+` | 越狱安装工具，保留 `+` |
| ELF Loader / ELF loader | `ELF Loader` | 端口 `9021` 载荷加载器；首次科普时可写作“ELF Loader（载荷加载器）” |
| PPSA97350 | `PPSA97350` | PS5VR 的 Title ID 与目录名 |
| ps5vr-helper | `ps5vr-helper` | 辅助载荷程序名 |
| HearBridge / HearBridge-PS5 | `HearBridge` / `HearBridge-PS5` | 蓝牙音频桥接组件 |
| The Handy / Handy | `The Handy` / `Handy` | 触觉外设品牌名 |
| Intiface | `Intiface` | 触觉设备中枢软件 |
| OpenXR | `OpenXR` | 手部骨骼关节点标准 |
| Harletty Bridge | `Harletty Bridge` | Atmos / DTS:X / Auro-3D 解码组件名 |
| SADIE II | `SADIE II` | 约克大学 HRTF 数据库名 |
| KU100 | `KU100` | 录音室假人头模标识（如 `录音室假人头 (KU100)`） |
| Sony / Discord / GitLab / GitHub / Ko-fi / Buy Me a Coffee | 保持原文 | 厂商与社区平台名 |

### 1.2 代理服务、流媒体平台与数据服务

| 类别 | 必须保留原文 |
|---|---|
| Debrid 网盘/解析服务 | `Real-Debrid`、`TorBox`、`Premiumize`、`DebridLink` |
| 流媒体聚合与插件生态 | `Stremio`、`Nuvio`、`Wuplay`、`YouTube`、`YouTube VR`、`SLR` |
| VR 片库规范 | `DeoVR`、`HereSphere` |
| 媒体服务器 | `Plex`、`Jellyfin`、`Emby` |
| 观影记录与元数据 | `Trakt`、`Simkl`、`MDBList`、`TMDB`、`IMDb` |
| 片段跳过与众包 | `TheIntroDB`、`SponsorBlock` |

### 1.3 音视频、HDR、画质与渲染技术

| 类别 | 必须保留原文 |
|---|---|
| 视频编码 | `AV1`、`HEVC`（`H.265`）、`H.264`（`AVC`）、`VP9`、`MVC`、`MV-HEVC` |
| HDR 与色彩 | `HDR`、`HDR10`、`HDR10+`、`HLG`、`Dolby Vision`、`SDR`、`Profile 5` / `Profile 7 FEL` / `Profile 8` / `Profile 10 AV1` / `Profile 20` |
| 空间与多声道音频 | `Dolby Atmos`、`DTS:X`、`DTS-HD Master Audio`、`Auro-3D`、`IAMF`、`HRTF` |
| 蓝牙音频编码 | `LHDC`、`LHDC v5`、`LDAC`、`aptX`、`aptX Adaptive`、`aptX Adaptive LL`、`aptX HD`、`aptX LL`、`AAC`、`SBC` |
| 画面增强与传输 | `FSR`、`SABR`、`ASVR`、`EAC`、`PGS`、`OLED`、`HMD` |
| 显示与状态标签 | `LIVE`（或 `直播`，状态徽标优先用 `直播`）、`AR`、`PoC`、`JAV`、`PIN`、`API`、`AI` |

### 1.4 网络、存储、安全与通用缩写

| 类别 | 必须保留原文 |
|---|---|
| 文件共享与传输协议 | `SMB`、`NFS`、`SFTP`、`FTP`、`FTPS`、`WebDAV`、`DLNA`、`UPnP`、`RSS`、`Atom`、`HTTP`、`HTTPS`、`SSH`、`TLS` |
| 加密与校验 | `SPKI`、`SHA256`、`CSRF`、`IP` |
| 连接与硬件接口 | `BLE`、`USB`、`LAN`、`QR`（中文可作 `二维码` 或 `QR 码`，**全项目统一使用 `二维码`**，仅在缩写对照表与 `QR` 专指技术名时保留 `QR`） |

> [!TIP]
> 仅当「QR」作为英文术语名词独立出现（如文档缩写表 `*[QR]: ...`）时保留 `QR`；界面提示如 `Scan the QR code` 统一译为 **`扫描二维码`**。

---

## 2. 核心导航与一级模块译名

### 2.1 文档顶层导航（`mkdocs.yml`）与主界面壳层（`vr_home.cpp`）

| 英文原文 | 统一译名 | 适用位置与说明 |
|---|---|---|
| Home | `首页` | `mkdocs.yml` 导航、YouTube/Wuplay 首页 |
| Get started | `快速上手` | `mkdocs.yml` 导航 |
| Library | `媒体库` | 顶栏双标签之一（与 `Settings` 并列），以及文档正文指代主界面的 Library |
| Settings | `设置` | 顶栏双标签之一、左侧导航栏标题、`mkdocs.yml` |
| Watch | `观看` | `mkdocs.yml` 导航 |
| Sources | `片源` | `mkdocs.yml` 导航、`Settings › Sources`、播放报错返回按钮 |
| Sound | `声音` / `音效` | **按语境严格区分**：<br>• `mkdocs.yml` 一级导航 `Sound` → **`声音`**<br>• `Settings › Audio › Sound`（均衡/风格预设）→ **`音效`** |
| Audio | `音频` | `Settings › Audio` 分类、播放控制条 `Audio` 菜单、音轨选择 |
| Headset | `头显` | `mkdocs.yml` 导航 |
| Reference | `参考` | `mkdocs.yml` 导航 |
| Help | `帮助` | `mkdocs.yml` 导航 |

### 2.2 `Virtual Theater` 与 `Virtual Cinema` 严格区分

> [!WARNING]
> 源码与手册中 `Virtual Theater` 与 `Virtual Cinema` 是两个**完全不同**的功能模块，严禁混译为同一个中文词！

| 英文原文 | 统一译名 | 模块说明 |
|---|---|---|
| Virtual Theater | **`虚拟影院`** | 平面 2D/3D 影片的 3D 渲染观影空间（A–E 排座椅、3 套灯光主题、200 分区画面环境光） |
| Virtual Cinema | **`虚拟影城`** | 由 TorBox / Premiumize / Real-Debrid 驱动的影视聚合浏览模块（榜单、演员、系列、收藏、3D 电影入口、Trakt/Simkl/MDBList 同步） |

### 2.3 `Settings` 左侧六大分类（`vr_ui.cpp`）

| 英文原文 | 统一译名 | 宽度备注（Rail 可用约 256 px） |
|---|---|---|
| Environment | `环境` | 2 字 |
| Audio | `音频` | 2 字 |
| Playback | `播放` | 2 字 |
| Sources | `片源` | 2 字 |
| Advanced | `高级` | 2 字 |
| About | `关于` | 2 字 |

### 2.4 一级功能模块、片源瓷贴与子页面

| 英文原文 | 统一译名 | 说明 |
|---|---|---|
| File Browser | `文件浏览` | 本机与 USB 文件浏览器 |
| Console storage / This PS5 | `主机存储` / `本机` | `This PS5` 作为列表标题译 `本机`，概念译 `主机存储` |
| Local and USB | `本地与 USB` | 片源开关与说明 |
| Local Folders | `本地文件夹` | `Settings › Sources` 子页 |
| Network folders | `网络文件夹` | SMB/NFS/SFTP/FTP/FTPS/WebDAV |
| Media servers | `媒体服务器` | DLNA / Plex / Jellyfin / Emby |
| Feeds | `订阅源` | RSS / Atom 视频源 |
| VR library / VR libraries | `VR 媒体库` | 原生服务器、DeoVR、HereSphere 片库 |
| Sites | `网站` | 片源开关中的站点集合 |
| Add a source / Add sources | `添加片源` | 按钮/向导标题 |
| Saved sources | `已保存片源` | 片源管理列表 |
| 3D Movies | `3D 电影` | Virtual Cinema 解锁专区 |
| Downloads | `下载` | Debrid 下载列表 |
| Virtual Environment | `虚拟环境` | 媒体库周围的 8K 360° 天空球 |
| Side panels | `侧边面板` | 媒体库主面板两侧辅助面板 |
| Hands & eyes | `手势与眼动` | 实验性输入模式 |
| Sense controllers | `Sense 控制器` | 控制器外观与指针设置 |
| Mirror to TV | `投屏到电视` | 将头显画面同步显示到电视 |
| Sound on the TV | `电视音频输出` | 将声音同步输出到电视 |
| Headphones | `蓝牙耳机` | `Settings › Audio › Headphones` 子页 |
| Smart autoplay | `智能自动播放` | Nuvio / Wuplay / 虚拟影城选流策略 |
| Skip segments | `跳过片段` | 片头/前情/预告/片尾跳过设置 |
| Subtitle translation | `字幕翻译` | AI 字幕翻译设置页 |
| Funscripts | `触觉脚本` | `Funscript` 复数 UI 标题；提及文件格式 `.funscript` 时保留原文 |
| Phone access | `手机访问` | 手机端配对与授权管理 |
| Settings on your phone | `手机端设置` | 侧栏二维码卡片与手册章节标题 |
| Software update | `软件更新` | `Settings › About` 子页 |
| What's new | `更新内容` | 版本更新日志弹窗与页面 |
| Debug logging | `调试日志` | 排障日志开关 |
| Support PS5VR | `支持 PS5VR` | 赞助与支持入口 |
| YouTube | `YouTube` | 保持英文原文 |
| Spatial | `空间视频` | YouTube 内的 360° 与 VR180 分区 |
| Wuplay | `Wuplay` | 保持英文原文 |
| Nuvio | `Nuvio` | 保持英文原文 |
| SLR | `SLR` | 保持英文原文 |
| Stremio addons / Stream addons | `Stremio 插件` / `片源插件` | 区分概念与设置项 |

### 2.5 内容分类与媒体库标签（YouTube / Wuplay / 虚拟影城 / SLR）

| 英文原文 | 统一译名 |
|---|---|
| Continue Watching | `继续观看` |
| Watchlist / Add to List / Remove from list | `想看清单` / `加入清单` / `移出清单` |
| Watch later | `稍后再看` |
| Liked videos | `赞过的视频` |
| Subscriptions | `订阅` |
| History | `观看历史` |
| Favorites | `收藏` |
| Collections | `合集` |
| Movies / Shows | `电影` / `剧集` |
| Specials | `特别篇` |
| Season / Episode | `季` / `集`（如 `第 1 季`、`第 3 集`） |
| Chapters | `章节` |
| Genres / Starring / Original Language / Country of Origin | `类型` / `主演` / `原始语言` / `国家/地区` |
| Popular / New / Trending / Upcoming / All time / For You | `热门` / `最新` / `趋势` / `即将上线` / `全部时间` / `为你推荐` |
| Originals / Compilations / Immersive Flat | `原创` / `合集` / `沉浸平面` |
| Japanese / JAV | `日本 / JAV` |
| Categories / Models / Studios | `分类` / `演员` / `片商` |
| Activity synchronization | `活动同步` |
| Synchronization / Synchronize | `同步` |

### 2.6 天空球、灯光主题、座椅与 HRTF 头模

| 类别 | 英文原文 → 统一译名 |
|---|---|
| **8K 天空球（Virtual Environment）** | `PS5VR` → `PS5VR`<br>`Penumbra` → `半影`<br>`Ringed giant` → `光环巨星`<br>`Glass cathedral` → `琉璃穹顶`<br>`Totality` → `全食`<br>`Light trails` → `流光`<br>`Plain` → `纯色` |
| **影院灯光主题（Lighting）** | `PlayStation 5` → `PlayStation 5`<br>`Classic` → `经典`<br>`Monochrome` → `单色` |
| **座椅排位（Seating row）** | `A · Front` → `A · 前排`<br>`B · Front middle` → `B · 中前`<br>`C · Middle` → `C · 中排`<br>`D · Rear middle` → `D · 中后`<br>`E · Back` → `E · 后排` |
| **HRTF 头模（Head）** | `Studio dummy (KU100)` → `录音室假人头 (KU100)`<br>`Average (H7)` → `标准头型 (H7)`<br>`Small head (H20)` → `小头型 (H20)`<br>`Small ears (H15)` → `小耳型 (H15)`<br>`Large ears (H18)` → `大耳型 (H18)`<br>`Wide head (H11)` → `宽头型 (H11)` |
| **手柄/手部外观** | `Frost` → `磨砂`<br>`Skeleton` → `骨架`<br>`Detailed` → `精细`<br>`Simple` → `简洁`<br>`Laser only` → `仅激光` |
| **手势与眼动模式** | `Hands` → `手势`<br>`Eyes + pinch` → `眼动 + 捏合`<br>`Eyes + blink` → `眼动 + 眨眼` |

---

## 3. 播放器与画质 / VR 格式术语

### 3.1 投影、立体格式与视角

| 英文原文 | 统一译名 | 备注 |
|---|---|---|
| Video type | `视频类型` | View 菜单 |
| 180° / VR180 | `180°` / `VR180` | 保留度数符号 `°` |
| 360° | `360°` | 保留度数符号 `°` |
| 360° cubemap / Cubemap (EAC) | `360° 立方体贴图` / `立方体贴图 (EAC)` | 简称可用 `360° 立方体` 适配窄控件 |
| Flat / Flat screen | `平面` / `平面屏幕` | 选项值译 `平面屏幕` |
| Flat movie background | `平面影片背景` | 选项：`虚拟影院` / `纯黑`（`Black`） |
| Fisheye | `鱼眼` | 如 `190° 鱼眼` |
| Equirectangular | `等距柱状投影` | 文档科普用 |
| 3D / 3D layout | `3D` / `3D 布局` | |
| 2D (mono) / Mono | `2D（单目）` / `单目` | |
| SBS / Side by side / 3D side by side | `SBS` / `左右并排` / `3D 左右`（窄按钮） | 完整描述可写 `3D 左右并排 (SBS)` |
| Half SBS | `半宽左右并排 (HSBS)` | |
| TB / OU / Top-bottom / 3D top-bottom | `TB` / `OU` / `上下排列` / `3D 上下`（窄按钮） | 完整描述可写 `3D 上下排列 (TB/OU)` |
| Half top-bottom | `半高上下排列` | |
| Frame-sequential / 3D frame sequential | `帧顺序 3D` / `3D 帧顺序` | 左右眼帧交替 |
| Swap eyes | `交换左右眼` | 解决深度反转 |
| MV-HEVC spatial video | `MV-HEVC 空间视频` | Apple 空间视频 |
| Passthrough / Passthrough (PoC) | `透视` / `透视 (PoC)` | 头显摄像头实景 |
| Passthrough filter | `透视降噪` | 选项：`关闭` / `清晰`（`Clean`）/ `影院`（`Cinema`） |
| Room brightness | `环境亮度` | 透视模式下真实房间亮度 |
| Camera rotation correction | `摄像头旋转校正` | 实验性设置 |
| Recenter / Recentre / Recenter view | **`重置视角`** | **统一英文美式 `Recenter` 与英式 `Recentre`** |
| Zoom | `缩放` | |
| Screen size | `屏幕尺寸` | 选项：`小` / `中` / `大` / `超大`（`Small/Medium/Large/Huge`） |
| Aspect ratio | `宽高比` | |

### 3.2 画质、帧率与影院灯光

| 英文原文 | 统一译名 | 备注 |
|---|---|---|
| Frame generation / Smooth motion | `补帧` / `流畅动态` | 技术名词 `frame generation` → **`补帧`**；界面菜单项 `Smooth motion` → **`流畅动态`** |
| Upscaling / Upscale + sharpen | `超分` / `超分 + 锐化` | `FSR` 保留原文 |
| Sharpening / Sharpen | `锐化` | |
| Tone mapping | `色调映射` | HDR10+ / Dolby Vision 适配 PS VR2 |
| Software decoder / Hardware decoder | `软解` / `硬解`（正文可作 `软件解码` / `硬件解码`） | |
| Screen illumination | `画面环境光` | 200 分区 + 48 分区实时氛围光 |
| Illumination intensity | `环境光强度` | |
| Playback brightness | `播放亮度` | 影院灯光 |
| Automatic credits lighting | `片尾自动亮灯` | 基于 TheIntroDB |
| Credits brightness | `片尾亮度` | |
| Full brightness before end | `结束前全亮` | |
| Dim for mid-credits scenes | `彩蛋片段压暗` | |
| Theater lighting | `影院灯光` | View 菜单与播放条 |
| Playback badges / Badge style / Display duration | `格式徽标` / `徽标样式` / `显示时长` | 样式：`实心` / `描边` / `纯文本` |
| Maximum stream bitrate | `最大流码率` | |
| Source continuity | `片源连贯性` | 剧集续播优选同片源 |
| Codec / Bitrate / Latency | `编码` / `码率` / `延迟` | |

### 3.3 音频与空间声场

| 英文原文 | 统一译名 | 备注 |
|---|---|---|
| Spatial audio | `空间音频` | 选项：`影院`（`Cinema`）/ `直出`（`Direct`）/ `关闭` |
| Ambisonics | `高阶环绕声 (Ambisonics)` | 简称 `Ambisonics` |
| Head-tracking / Head-tracked | `头部追踪` | |
| Room (reflections) | `房间混响` | 选项：`关闭` / `轻微`（`Light`）/ `完整`（`Full`） |
| Night mode | `夜间模式` | 均衡爆破与人声动态 |
| Sound test | `声场测试` | 播放方位测试音 |
| Audio delay | `音频延迟` | 正值延后、负值提前（唇音同步） |
| Audio track | `音轨` | |
| Original Audio | `原始音轨` | 首选音轨语言默认值 |
| File's default | `文件默认` | |
| Volume / Boost / Mute | `音量` / `增益` / `静音` | |
| Sound presets (`Flat` / `Bass boost` / `Bass cut` / `Treble boost` / `Voice`) | `平坦` / `低音增强` / `低音减弱` / `高音增强` / `人声` | |

### 3.4 播放控制、字幕与触觉轴

| 英文原文 | 统一译名 | 备注 |
|---|---|---|
| Play bar | `播放条` | |
| Seek | `拖动进度` / `跳转` | 视上下文：`Seek +10 s` → `快进 10 秒` |
| Resume | `继续播放` / `续播` | |
| Queue | `播放队列` | |
| Playlist | `播放列表` | |
| Subtitle / Subtitles | `字幕` | |
| Forced / Forced only | `强制字幕` / `仅强制字幕` | |
| Auto-sync | `自动同步` | |
| Delay / Size / Position / Background / Outline / Bold / Style | `延迟` / `字号` / `位置` / `背景` / `描边` / `粗体` / `样式` | 字幕设置项 |
| Embedded text translation | `内嵌文本翻译` | |
| Picture subtitles | `图形字幕` | 如 PGS |
| Choose a stream / Streams / Alternatives | `选择流` / `流` / `备选源` | 流媒体选源 |
| Skip Intro / Skip Recap / Skip Preview / Skip Credits / Skip to Next Scene | `跳过片头` / `跳过前情` / `跳过预告` / `跳过片尾` / `跳至下一幕` | |
| Next episode / You're watching | `下一集` / `正在播放` | |
| Funscript 轴名 | `L0 Stroke` → `L0 往复`<br>`L1 Surge` → `L1 前后`<br>`L2 Sway` → `L2 左右`<br>`R0 Twist` → `R0 旋转`<br>`R1 Roll` → `R1 侧倾`<br>`R2 Pitch` → `R2 俯仰`<br>`V0 Vibration` → `V0 震动` | 保留通道编号（`L0`–`V0`）便于与脚本对应 |

---

## 4. 设置项与通用操作动词（适配 VR 按钮宽度）

> [!NOTE]
> VR 界面控件宽度紧凑（`CTL_ACTION` 胶囊、弹窗按钮约 270 px、左侧栏约 256 px、单选值约 224 px）。**按钮与操作动词一律控制在 2–4 个汉字，严禁加句号**。

### 4.1 核心操作动词

| 英文原文 | 统一译名 | 英文原文 | 统一译名 |
|---|---|---|---|
| Play | `播放` | Retry / Try again | `重试` |
| Pause | `暂停` | Remove | `移除` |
| Resume | `继续`（弹窗）/ `继续播放`（菜单） | Delete | `删除` |
| Stop | `停止` | Edit | `编辑` |
| Cancel | `取消` | Add | `添加` |
| Save | `保存` | Test | `测试` |
| Back / Go Back | `返回` | Check now | `立即检查` |
| Next | `下一步`（向导）/ `下一个`（列表） | Update now | `立即更新` |
| Previous | `上一步`（向导）/ `上一个`（列表） | Restart now | `立即重启` |
| Done | `完成` | Sign in | `登录` |
| Confirm | `确认` | Sign out | `退出登录` |
| Apply | `应用` | Sign in again | `重新登录` |
| Reset | `重置` | Reset to default | `恢复默认` |
| Pair | `配对` | Connect | `连接` |
| Disconnect | `断开` | Reconnect | `重连` |
| Enable | `启用` | Disable | `禁用` |
| Open | `打开` | Close | `关闭` |
| Quit | `退出` | Refresh | `刷新` |
| Search | `搜索` | Select | `选择` |
| Create | `创建` | Import | `导入` |
| Show | `显示` | Hide | `隐藏` |
| Allow | `允许` | Deny | `拒绝` |
| Keep | `保留` | Change | `更改` |
| Replace | `替换` | Clear | `清除` |
| Forget | `忽略`（蓝牙/密钥语境） | Revoke | `撤销` |
| Approve | `批准` | Discard | `丢弃` |
| Rescan | `重新扫描` | Find | `查找` |
| Assign script | `分配脚本` | Clear assignment | `清除分配` |
| Stop devices | `停止设备` | Rearm devices | `重新就绪` |
| Arm network devices | `启用网络设备` | Read | `阅读` |

### 4.2 状态值与常见提示

| 英文原文 | 统一译名 | 英文原文 | 统一译名 |
|---|---|---|---|
| On | `开` | Off | `关` |
| Auto / Automatic | `自动` | Default | `默认` |
| None | `无` | Unknown | `未知` |
| All | `全部` | Selected | `已选` |
| Loading / Loading… | `加载中…` | Connecting / Connecting… | `连接中…` |
| Searching… | `搜索中…` | Pairing… | `配对中…` |
| Please wait | `请稍候` | Paired | `已配对` |
| Connected | `已连接` | Disconnected | `已断开` |
| Not connected | `未连接` | Locked | `已锁定` |
| Unavailable | `不可用` | Unreleased | `未上映` |
| Read-only | `只读` | None yet | `暂无` |
| Nothing here | `暂无内容` | No matching models | `无匹配模型` |
| Playback Error | `播放出错` | Update available | `有可用更新` |
| Quit PS5VR? | `退出 PS5VR？` | | |

### 4.3 二次确认按钮规范（Two-press buttons）

源码中部分危险操作采用“点一次进入待确认状态，再点一次执行”的设计，统一使用 `操作？` 或 `操作 - 确定？` 紧凑写法：

| 英文原文 | 统一译名 |
|---|---|
| `Sign out - sure?` | `确认退出？` |
| `Forget - sure?` | `确认忽略？` |
| `Revoke - sure?` | `确认撤销？` |
| `Clear key?` | `确认清除？` |

---

## 5. 手柄与按键名称规范

### 5.1 符号与标准译名（对应 `mkdocs.yml` 中 `pymdownx.keys`）

| `mkdocs.yml` 键名 | 英文显示 | 中文规范显示 | 说明 |
|---|---|---|---|
| `++cross++` | `✕ Cross` | **`✕ 键`**（UI 图标旁简写 `✕`；`mkdocs.yml` `key_map` 设为 `✕ Cross` 或 `✕ 确认`，全局推荐 `✕ 键`） | 避免直译“叉键”口语歧义；表格键位说明统一用 `✕ 键` / `✕` |
| `++circle++` | `○ Circle` | **`○ 键`** | 圆圈键 |
| `++square++` | `□ Square` | **`□ 键`** | 方块键 |
| `++triangle++` | `△ Triangle` | **`△ 键`** | 三角键 |
| `++options++` | `Options` | **`Options`** | 保留英文官方键名 |
| `++create++` | `Create` | **`Create`** | 保留英文官方键名 |
| `++touchpad++` | `Touchpad` | **`触摸板`** | 手册键位可写 `触摸板` |
| `++ps++` | `PS` | **`PS 键`** / **`PS`** | 按键标签 `PS` |
| `++l1++` / `++r1++` | `L1` / `R1` | **`L1`** / **`R1`** | 保留英文 |
| `++l2++` / `++r2++` | `L2` / `R2` | **`L2`** / **`R2`** | 保留英文 |
| `++l3++` / `++r3++` | `L3` / `R3` | **`L3`** / **`R3`** | 保留英文 |
| `++lstick++` | `Left stick` | **`左摇杆`** | |
| `++rstick++` | `Right stick` | **`右摇杆`** | |
| `++stick++` | `Stick` | **`摇杆`** | Sense 控制器单侧摇杆 |
| `++dpad++` | `D-pad` | **`方向键`** | |
| `++trigger++` | `Trigger` | **`扳机`** | Sense 控制器扳机键 |
| `++grip++` | `Grip` | **`握把键`** | Sense 控制器侧握键 |

### 5.2 源码页脚提示键位（`vr_home.cpp` / `Hint`）

- `vr_home.cpp` 中 `h.key` 内部判定字面量 **`"X"`、`"O"`、`"TRI"`、`"SQ"`** 是渲染圆形 PlayStation 图标的控制键，**严禁翻译或修改**；只允许翻译 `h.label`（如 `"Select"` → `"选择"`、`"Back"` → `"返回"`、`"Refresh"` → `"刷新"`）。
- `draw_release_notes` 中的按键徽标 `"L1"`、`"X"`、`"R1"` 保持原文；提示行 `"UP / DOWN to scroll    L1 / R1 to page    X or O to close"` 译为 `"↑ / ↓ 滚动    L1 / R1 翻页    ✕ 或 ○ 关闭"`。
- `app_osd_draw.cpp` 中 `"Cross confirms and arms. Circle cancels."` 译为 `"按 ✕ 确认并启用，按 ○ 取消。"`。

---

## 6. 严禁翻译的协议 / 代码 / 配置禁区

以下内容**一旦翻译或误改将直接导致编译失败、崩溃、鉴权失效、构建 `--strict` 报错或配置损坏**，审核时必须零容忍检查：

1. **JSON 键与配置文件键名**：所有 JSON 字段名、`.ini` 键名（如 `sources.ini` 中的 `"dlna"`、`"network"`、`"rss"`、`"sites"`、`"nuvio"`、`"slr"`、`"wuplay"`、`"youtube"`）及配置文件值枚举。
2. **URL 路径、路由与查询参数**：如 `/`、`/save`、`/link`、`/sources`、`/sources/manage`、`/sources/pair?next=settings`、`/sources/import/confirm`、`/sources/trust/forget`、`/signin/status`、`/premiumize/status`、`/shot` 等。
3. **API 字段、HTTP 头与 Cookie 名**：如 `X-Frame-Options`、`Content-Security-Policy`、`Set-Cookie`、`Location`、`content-type`、`application/x-www-form-urlencoded`、`PS5VRSource`、`PS5VRPairNonce`、`csrf`、`revision`、`trust_revision`、`config_revision`、`approval`、`public_key`、`confirm`。
4. **C/C++ 枚举、宏、标识符与内部键**：如 `CTL_TOGGLE`、`CTL_CHOICE`、`CTL_ACTION`、`CTL_SLIDER`、`CTL_INFO`、`CTL_LINK`、`CAT_ENVIRONMENT`、`SRC_DLNA_LIST`、`S_CINEMA_ENABLE`、`"net:"` 焦点键前缀、`key("link_replace")` 等。
5. **文件路径、扩展名与代码字面量**：如 `/data/homebrew/`、`PPSA97350`、`manifest.json`、`.mkv`、`.mp4`、`.ssif`、`.funscript`。
6. **变量名、函数名、类名、内部日志**：尤其是 **`eng_bt`**、`eng_boot_log`、`eng_boot_trace` 及所有 `fprintf`/`syslog`/调试日志标签前缀、错误码名。
7. **HTML 属性与表单提交值**：所有 `id`、`name`、`class`、`data-*`、`type`、`autocomplete`、`method`、`action`、`href`、`src` 以及 `<input value="...">` / `<option value="...">` 中的机器值（例如 `value=yes`、`value=forget-this-destination`、`value=verified-this-fingerprint`）。
8. **`printf` 与格式化占位符**：`%s`、`%d`、`%u`、`%02u`、`%.1f`、`%%`、`\n`、`\r\n`、`\"`、UTF-8 十六进制转义（如 `\xE2\x80\xA6`）及其参数顺序与数量。
9. **`pymdownx.keys` 按键语法**：Markdown 文档中的 **`++cross++`**、**`++circle++`**、**`++square++`**、**`++triangle++`**、**`++options++`**、**`++l1+r1+touchpad++`** 等双加号键名**绝不可翻译**（仅修改 `mkdocs.yml` 中 `pymdownx.keys.key_map` 的右侧显示值）。
10. **Markdown 图片、链接、锚点与截图占位注释**：
    - 图片路径与相对链接目标（`docs/user-guide/assets/...`、`../watch/cinema.md`）
    - 截图自动化注释 `<!-- shot: xxx | ... -->`（保留 `shot:` ID 与结构）
    - MkDocs 扩展语法（`!!! note`、`=== "DualSense"`、`{ .lead }`、`#锚点`）
    - YAML Frontmatter 的**键名**（如 `description:`、`title:` 键名保留，仅翻译 `description:` 的值）。
11. **`vr_home.cpp` 提示分割符**：`draw_note()` 与 `draw_sign_card()` 会查找 `" - "` 或 `" \xE2\x80\x94 "`（` — `）把提示拆分为「大标题」与「副说明」。翻译此类单字符串提示时，**必须保留 `" - "` 或 `" — "` 分隔符**（且不要误删两侧空格）。

---

## 7. 中文排版规范

1. **中英文与数字间距（盘古之白）**：
   - 中文与英文字母、阿拉伯数字之间加**一个半角空格**。
   - 示例：`支持 8K 120 Hz 硬解`、`共 6 个虚拟环境`、`播放 3D 电影`、`连接 Real-Debrid 账号`、`扫描二维码或打开设置页`。
   - 紧跟单位符号 `%`、`°` 时数字与符号间不加空格，符号后接中文时加空格：`180° 视频`、`360° 全景`、`60% 亮度`、`+40 ms 延迟`、`15 s 渐变`。
   - 括号外侧视英文/中文环境合理留白；全角括号 `（）` 内侧不加空格。
2. **标点符号**：
   - 长句、说明文字、用户手册正文一律使用**全角中文标点**：`，。：；？！（）` 及弯引号 **`“”`**、**`‘’`**（菜单层级面包屑统一保留 **` › `**）。
   - 代码、命令行、URL、版本号、小数点、比例（`16:9`）、音频格式（`DTS:X`）、时间（`12:30`）内部保持半角标点。
   - 省略号统一使用 `…`（UTF-8 `\xE2\x80\xA6`），不使用三个英文句点 `...`。
3. **VR 界面按钮与标签风格**：
   - 按钮、标签、设置行标题、选项值**不加末尾句号**。
   - 简短说明（`setting.desc`、副标题）精炼直白，尽量控制在单行 20–30 汉字以内，不加多余句号。
   - 弹窗正文与错误说明（多句完整句子）正常使用全角标点 `，。？`。
4. **语态与句式**：
   - 优先使用主动语态与直接祈使句，删去英式冗余代词（如“你的”“它们的”）与生硬翻译腔。
   - 示例：`"Scan the QR code with your phone"` → **`"用手机扫描二维码"`**（不要写成“使用你的手机去扫描这个 QR 代码”）。
   - 示例：`"Pause when headset is off"` → **`"摘下头显自动暂停"`**。
   - 示例：`"Only these hosts. You can turn this off at any time."` → **`"仅限以上主机，可随时关闭。"`**。
5. **字体与字符兼容性提醒**：
   - 在改动 C++ 运行时渲染字符串前，必须确认 UI 字体图集已包含简体中文字符集，避免出现豆腐块（`□`）；对符号 `×`（乘号/叉号 `U+00D7`）、`△`（`U+25B3`）、`□`（`U+25A1`）、`○`（圆环绘制）、`…`（`U+2026`）、`↓`/`↑`、`·`（`U+00B7`）沿用仓库现有 UTF-8 编码方式。
