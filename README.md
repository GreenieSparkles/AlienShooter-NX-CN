![孤胆枪手（Alien Shooter）Switch 中文汉化版](docs/cover.jpg)

# AlienShooter-NX 中文汉化版（Nintendo Switch）

> 本仓库是 **[HaoJun0823/AlienShooterCHS](https://github.com/HaoJun0823/AlienShooterCHS)** 的 **fork**，分支 `cn-localization`。  
> PC 汉化源码 / 文本 / 原始中文字库素材来自 **[@HaoJun0823](https://github.com/HaoJun0823)**：<https://github.com/HaoJun0823/AlienShooterCHS/releases/>  
> Switch 移植原项目：**[Bonanno1234/AlienShooter-NX](https://github.com/Bonanno1234/AlienShooter-NX)**（原作者 **Bonanno1234 / Bonano**）。  
> 中文汉化 / 整合：**一个没有人看的UP主**（就是本仓库作者 **GreenieSparkles**，B站 UID 122607497）。

## Release 附件（NRO / NSP + 汉化文件）

Release 包含**中文版 NRO / NSP** 和**汉化改动过的游戏文件**（字库 / 文本 / 启动图），**不包含任何完整游戏数据**（不含关卡、音频、模型、原版贴图）。

- `AlienShooter.nro` — 中文版 NRO（hbmenu 运行版）
- `AlienShooter-NX-CN.nsp` — 中文版安装包 NSP
- `AlienShooter-NX-CN-localized-game-files.zip` — 汉化改动过的游戏文件（fontcn/、text_zh/、localized_game_files/vid/game_logo.bmp）
- 用法：
  1. 自备原版《孤胆枪手》（Alien Shooter）PC 游戏数据。
  2. 按原项目 [Bonanno1234/AlienShooter-NX](https://github.com/Bonanno1234/AlienShooter-NX) 的说明构建 Switch 移植版（或使用已有的 Switch 移植版包）；中文文本 / 字库原始素材来自 [HaoJun0823/AlienShooterCHS](https://github.com/HaoJun0823/AlienShooterCHS)。
  3. 把 `AlienShooter-NX-CN-localized-game-files.zip` 里的文件按相对路径覆盖到移植版的数据目录（`switch\alienshooter\data\`）。
  4. 用本 Release 的 `AlienShooter.nro`（或 `AlienShooter-NX-CN.nsp`）启动，即可得到与中文整合包相同的汉化效果。
- 完整清单（大小 / SHA-256）：[LOCALIZED_GAME_FILES.md](LOCALIZED_GAME_FILES.md)

---

**项目：AlienShooter-NX 中文整合包**  
本体：**《孤胆枪手》（Alien Shooter）** Switch 移植版中文整合  
版本：**1.0**（整合包版本，不是游戏版本）  
原项目：<https://github.com/Bonanno1234/AlienShooter-NX>  
汉化补丁来源：兰德里奥_HaoJun0823（GitHub [@HaoJun0823](https://github.com/HaoJun0823)）：<https://www.bilibili.com/video/BV1SWHa6aEXk> ｜ PC 汉化开源：<https://github.com/HaoJun0823/AlienShooterCHS/releases/>  
更新时间：**2026-12-26**

> 本包为民间整合版，非官方。  
> 本包未做完整通关测试；主菜单 BGM 存在不明原因爆音；启动加载会稍慢，详见“已知问题与测试范围”。

---

## 署名与分工

| 角色 | 归属 |
|---|---|
| 游戏本体 / 版权 | **Sigma Team / Alien Shooter 原权利方** |
| Switch 移植原项目 | **AlienShooter-NX**：<https://github.com/Bonanno1234/AlienShooter-NX> |
| 原项目作者 | **Bonanno1234（Bonano）** |
| 汉化补丁来源 | **兰德里奥_HaoJun0823**：<https://www.bilibili.com/video/BV1SWHa6aEXk> | ｜ PC 汉化开源：<https://github.com/HaoJun0823/AlienShooterCHS/releases/>
| NRO 中文识别 / 960 帧字库 / UI 与字体放大 / NRO、NSP 制作 / 图标 / 启动图 / 文档 | **一个没有人看的UP主**（SWTCH整合，B站 UID 122607497） |

补充说明：

- **“原项目作者 Bonanno1234（Bonano）”** 指 Switch 移植原项目 **AlienShooter-NX** 的作者；
- 中文识别、中文字库、UI/字体放大、NSP 重打包、图标和启动图属于整合/汉化部分，不应和原项目作者混为一谈；
- 中文文本与原始中文字库素材来自 **兰德里奥_HaoJun0823** 的汉化补丁；
- NRO 内嵌标题：`孤胆枪手`；NRO 作者：`Bonano / 一个没有人看的UP主`；NRO 图标已修改；
- NSP 标题：`孤胆枪手`；NSP 发布者：`Bonano / 一个没有人看的UP主`；NSP 图标已修改；
- 启动图保留 `汉化 BY Haojun0823`，并加入 `SWTCH整合：一个没有人看的UP主`。

---

## 这一版做了什么

### 一、Switch 移植原项目

使用 **Bonanno1234 / AlienShooter-NX** 的 Switch 移植版作为基础：

<https://github.com/Bonanno1234/AlienShooter-NX>

保留原项目功能：原版战役与扩展、自由瞄准、触屏、720p 渲染、音频、存档与选项等。

### 二、中文文本改造成 GBK 直接识别

- 中文文本来自 PC 中文版的 `Text\*.txt` 和 `strings.ini`，编码为 **GBK**；
- 修改 NRO 的文本解码逻辑，直接识别 GBK 与 ASCII，不需要把文本转成 UTF-8；
- 内置映射表覆盖本包实际用到的 **808 个 GBK 双字节**，其中 **771 个为汉字**，其余为全角标点、引号、俄文注释等；
- 启动图中原有的 `汉化 BY Haojun0823` 署名保留。

### 三、中文字库改为 960 帧

- 最终字库：**960 帧**、**64×15** 排列；
- 帧布局：
  - 0–127：ASCII；
  - 128–935：GBK 双字节字形；
  - 936–959：留空；
- 实际使用 **936 帧**；
- 三套字体均使用 960 帧。

### 四、字体与 UI 调整

- 字体尺寸：
  - `001font.tga`：15×21（原版 12×17）
  - `002font.tga`：9×12（原版 7×9）
  - `003font.tga`：7×9（原版 5×7）
- UI 整体缩放 1.4 倍；
- 中文字形使用思源黑体（SourceHanSansHWSC-VF）重新生成；
- NRO 优先加载 `data\fontcn\`，原版 `data\Font\` 保留。

### 五、NRO 与 NSP

- NRO：`switch\alienshooter\AlienShooter.nro`
  - 内部标题：`孤胆枪手`
  - 作者字段：`Bonano / 一个没有人看的UP主`
  - 图标：新 256×256 图标
- NSP：`AlienShooter_Bonano_960大字.nsp`
  - 标题 ID：`0100415331424f00`
  - 版本：1.0.0
  - 内部标题：`孤胆枪手`
  - 发布者字段：`Bonano / 一个没有人看的UP主`
  - 图标：新 256×256 图标
  - 内置 960 帧可执行文件，**不是转发器**，不读取外部 `AlienShooter.nro`
- NSP 与 NRO 共用同一份 SD 数据；NSP 不能脱离 `switch\alienshooter\data\` 运行。

### 六、启动图、图标与文档

- 启动图：`switch\alienshooter\data\Vid\game_logo.bmp`
  - 由原版 249×124 压紧为 **249×112**；
  - 保留 `汉化 BY Haojun0823`；
  - 新增 `SWTCH整合：一个没有人看的UP主`；
  - 两位作者的字号都已放大。
- NRO 和 NSP 图标均替换为新的中文图标；
- 包根目录提供 `说明文件.md`、`常见问题.md`、`发布说明.md` 三份文档。

---

## 已知问题与测试范围

| # | 项目 | 说明 |
|---|---|---|
| 1 | **主菜单 BGM 爆音** | 主菜单背景音乐存在**不明原因爆音/杂音**，暂时没有定位和修复，测试时请留意音量 |
| 2 | **未做完整通关测试** | 已验证基础启动、中文显示、UI/字体、NRO/NSP 启动、NSP 标题/作者/图标；未从头到尾完整通关 |
| 3 | **启动加载会稍慢** | 启动时需要转换三套 960 帧中文字库，属于正常现象，不是卡死，请耐心等待 |
| 4 | **NSP 需要签名补丁** | 自制 NSP 不是官方签名；需 Atmosphère + signature patches，未在所有安装器/系统版本上逐一验证 |
| 5 | **NSP 是游戏本体** | 不是“转发外部 NRO 的启动器”；NSP 内含 960 帧可执行文件，数据仍从 SD 读取 |
| 6 | **NSP 文件名保留原样** | 文件名为 `AlienShooter_Bonano_960大字.nsp`，安装后桌面标题为 `孤胆枪手` |
| 7 | **NRO 文件名/目录不能乱改** | 保持 `AlienShooter.nro` 与 `switch\alienshooter\`，避免路径/存档问题 |
| 8 | **字库必须配套** | 必须使用本包配套的 960 帧 `data\fontcn\`；字库不一致可能乱码或缺字 |
| 9 | **未测试所有环境** | 未测试底座、其他手柄、HD 震动、长时间稳定性等；目前只做过 Switch Lite 环境基础测试 |
| 10 | **无完整通关存档** | 本包不保证带通关存档；发布前建议清理包内测试存档和日志 |

---

## 文件与校验

当前包内主要文件：

```
孤胆枪手\
├─ AlienShooter_Bonano_960大字.nsp   5,559,000 字节
├─ 说明文件.md
├─ 常见问题.md
├─ 发布说明.md
└─ switch\alienshooter\
   ├─ AlienShooter.nro              9,002,472 字节
   └─ data\
      ├─ fontcn\                    三套 960 帧中文字库
      └─ Vid\game_logo.bmp           249×112 启动图
```

关键校验：

| 文件 | 大小（字节） | SHA-256 |
|---|---:|---|
| `AlienShooter_Bonano_960大字.nsp` | 5,559,000 | `37B28F7BF11DE6B382C9707D2E979EE8D57BF44693251AE97F54A15E2B7972E8` |
| `switch\alienshooter\AlienShooter.nro` | 9,002,472 | `A151A17432276945717CA52CF341D2DEA1D6DFF82FDE4A3FB92D7995CFE7F41D` |
| `switch\alienshooter\data\Vid\game_logo.bmp` | 83,830 | `1A7F72661714D51DFF1D7DC03909676D8CFC9D13DF9C6BCF98824E593E389A28` |
| `switch\alienshooter\data\fontcn\001font.tga` | 1,013,804 | `DB6DE883257365FD257BE87B3DB32473B03A027F9EA10004A100F18FE0177801` |
| `switch\alienshooter\data\fontcn\002font.tga` | 374,444 | `E38047191F8DE6F6C9617D203CFB24A2AA034799A4EF7022EB50C498B52BEFA9` |
| `switch\alienshooter\data\fontcn\003font.tga` | 230,444 | `9188F57B3D54432EB2F9D43EF5F31FE577C22FB2840D1CB2905FD9BF4D8FCE9B` |

---

## 安装与启动（简版）

1. 准备 **Atmosphère** 环境；
2. 把 `switch` 文件夹整个复制到 SD 卡根目录；
3. 可直接用 hbmenu 启动 `switch\alienshooter\AlienShooter.nro`；也可安装根目录的 `AlienShooter_Bonano_960大字.nsp`，从桌面标题 `孤胆枪手` 启动；
4. NSP 与 NRO 共用 `switch\alienshooter\data\`；不能只复制 NRO；
5. 升级前备份 `switch\alienshooter\saves\` 和 `data\`。

> 详细安装、汉化范围、操作、已知问题见 `说明文件.md` / `常见问题.md`。  
> Q群：**1107681958**。

---

## 鸣谢

| 部分 | 谁做的 |
|---|---|
| 游戏本体 / 版权 | **Sigma Team / Alien Shooter 原权利方** |
| Switch 移植原项目 | **AlienShooter-NX**（原作者：**Bonanno1234 / Bonano**） |
| 汉化补丁来源 | **兰德里奥_HaoJun0823**：<https://www.bilibili.com/video/BV1SWHa6aEXk> |
| NRO 中文识别 / 960 帧字库 / UI 与字体放大 / NRO、NSP 制作 / 图标 / 启动图 / 文档 | **一个没有人看的UP主**（SWTCH整合，B站 UID 122607497） |

**免责声明：本整合包仅供学习交流使用，请于下载后 24 小时内删除。请支持正版。游戏本体、美术、音频、剧本等版权归原权利人所有；Switch 移植原项目 AlienShooter-NX 版权归原作者 Bonanno1234（Bonano）所有；汉化补丁相关文本/字库/启动图署名版权归兰德里奥_HaoJun0823 所有。本包为民间整合版，非官方；本包免费分享，严禁倒卖。如果你付了钱买这个包，你被骗了。**

---

## 2026-12-27 按键提示更新

- `text_zh/strings.ini`：`SpaceBar=按 A 继续`、`AnyKeyForRebirth=按 A 重生`、`Help=活下去`（F1 无手柄映射，不再提示 F1）
- 同时同步 `docs_from_release/` 与最终发布说明
- 实际按键映射与文本改写见 `CONTROLS_SWITCH.md`
