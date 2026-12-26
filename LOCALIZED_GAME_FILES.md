# AlienShooter-NX 中文版：被汉化修改的游戏文件清单

> 依据：`D:\主机掌机\NSLITE\孤胆枪手\Alien Shooter-NX\` 最终发布包 vs `D:\主机掌机\NSLITE\AlienShooter_NX_v1.22_测试\` 原始 Switch 发布包（同路径哈希对比）。不是用 PC 参考目录推的。

## 新增字库（3 个）

- `fontcn/001font.tga` — 1,013,804 B — `db6de883257365fd257be87b3db32473b03a027f9ea10004a100f18fe0177801`
- `fontcn/002font.tga` — 374,444 B — `e38047191f8de6f6c9617d203cfb24a2aa034799a4ef7022eb50c498b52befa9`
- `fontcn/003font.tga` — 230,444 B — `9188f57b3d54432eb2f9d43ef5f31fe577c22fb2840d1cb2905fd9bf4d8fce9b`

## 被替换的文本（65 个 Text 文件 + strings.ini）

- `strings.ini` — 2,663 B — `563d2624bf58afd24025836855356ccddc49d75152a575062dd27e3e437a1bba`
- `Text/addon2end_03.txt`
- `Text/addon2level_01.txt`
- `Text/addon2level_02.txt`
- `Text/addon2level_03.txt`
- `Text/addon2level_04.txt`
- `Text/addon2level_05.txt`
- `Text/addon2story_01.txt`
- `Text/addon2story_02.txt`
- `Text/addon2story_03.txt`
- `Text/addon2story_04.txt`
- `Text/addon2story_05.txt`
- `Text/addon_level_01.txt`
- `Text/addon_level_02.txt`
- `Text/addon_level_03.txt`
- `Text/addon_level_04.txt`
- `Text/addon_level_05.txt`
- `Text/addon_level_06.txt`
- `Text/addon_story_01.txt`
- `Text/addon_story_02.txt`
- `Text/addon_story_03.txt`
- `Text/addon_story_04.txt`
- `Text/addon_story_05.txt`
- `Text/ammo_01.txt`
- `Text/ammo_02.txt`
- `Text/ammo_03.txt`
- `Text/ammo_04.txt`
- `Text/ammo_05.txt`
- `Text/ammo_06.txt`
- `Text/ammo_07.txt`
- `Text/ammo_08.txt`
- `Text/ammo_09.txt`
- `Text/credits.txt`
- `Text/end.txt`
- `Text/enough.txt`
- `Text/item_720.txt`
- `Text/item_721.txt`
- `Text/item_722.txt`
- `Text/item_723.txt`
- `Text/item_724.txt`
- `Text/item_725.txt`
- `Text/item_726.txt`
- `Text/item_727.txt`
- `Text/item_728.txt`
- `Text/item_729.txt`
- `Text/item_730.txt`
- `Text/item_731.txt`
- `Text/level_01.txt`
- `Text/level_02.txt`
- `Text/level_03.txt`
- `Text/level_04.txt`
- `Text/level_05.txt`
- `Text/level_06.txt`
- `Text/level_07.txt`
- `Text/level_08.txt`
- `Text/level_09.txt`
- `Text/level_10.txt`
- `Text/weapon_01.txt`
- `Text/weapon_02.txt`
- `Text/weapon_03.txt`
- `Text/weapon_04.txt`
- `Text/weapon_05.txt`
- `Text/weapon_06.txt`
- `Text/weapon_07.txt`
- `Text/weapon_08.txt`
- `Text/weapon_09.txt`

## 被替换的启动图

- `Vid/game_logo.bmp` — 83,830 B — `1a7f72661714d51dff1d7dc03909676d8cfc9d13df9c6bcf98824e593e389a28`

## 对照原始 v1.22 包还发现

- 移除了旧加载图 `Vid/loading.bmp`（原发布包存在，最终发布包不存在）; 这不是字体/文本汉化文件。
- 新增了 `.exe`、移除了旧 `开始游戏.exe`；属于发布打包差异，不算汉化文本/字库/贴图。

## 仓库对应位置

- `fontcn/` = 新增字库
- `text_zh/Text/` = Text 文件（其中 65 个相对原始包有改动）
- `text_zh/strings.ini` = 被替换的英文字符串表
- `localized_game_files/vid/game_logo.bmp` = 被替换的启动图

## 未改动的数据

- `data/Font/` 仍是原版字体（NRO 加载时优先读 `fontcn/`）
- 其余 Text 文件与原始包相同；游戏中其余音频/地图/贴图不是本次汉化修改。

## 注意

AlienShooter 中文文本与原始中文字库素材来自兰德里奥_HaoJun0823 的汉化补丁；发布前确认原汉化者许可。960 帧字库配套 NRO 使用，不能与旧版字库混用。
