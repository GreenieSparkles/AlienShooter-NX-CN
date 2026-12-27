# AlienShooter 中文版：Switch 按键映射（按键提示适配）

这次新增的「按键提示适配」只改 `text_zh/strings.ini`，没有改可执行文件。

- `SpaceBar=按 A 继续`
- `AnyKeyForRebirth=按 A 重生`
- `Help=活下去`（F1 没有手柄映射，不再提示 F1）

源码实际映射（`src/game/input_as.cpp` 的 `__SWITCH__` 分支）：

| 操作 | Switch 按键 |
|---|---|
| 移动 | 左摇杆 / 十字键 |
| 自由瞄准 | 右摇杆 |
| 开火 / 确认 | ZR / A |
| 副操作（鼠标右键）/ 核弹 | ZL / Y |
| 返回 / 暂停 | B / + |
| 切换武器 | L / R |
| 手电筒 | X |
| HUD / 统计 | − |
| 触屏 | 菜单、商店、瞄准 |

源码里 `NORTH` = Y、`WEST` = X；所以副操作是 ZL/Y，不是 X/Y 互换的旧说明。
