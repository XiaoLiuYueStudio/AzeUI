# AzeUI · 艾泽工坊 UI 库

面向魔兽世界插件开发的 Lua 界面组件。AzeUI 0.3.0 可独立安装，小六月·时光 1.2.0 中也包含相同版本。无需安装小六月主插件，不需要访问网络或登录工坊。

[下载 AzeUI](https://github.com/dreamwwb-cmyk/AzeUI/releases) · [示例插件](examples/AzeUIExample) · [参与维护](CONTRIBUTING.md)

## 三步做一个信息面板

1. 将发布包中的 AzeUI 目录放入时光服 Interface/AddOns。若已有相同版本，保留一份即可。
2. 在自己的插件 TOC 中写入 `## Dependencies: AzeUI`，在其后列出 Lua 文件名。
3. 在 Lua 文件中创建组件，并用自己的插件名为窗口命名。

```lua
local ui = AzeUI
local f = ui:Panel("MyAddonOverview", 360, 180)
f.title:SetText("战斗概览")
local b = ui:Button(f, "关闭", "primary", 96, 26)
b:SetPoint("CENTER")
b:SetScript("OnClick", function() ui:HidePanel(f) end)
```

## 常用接口

| 接口 | 用法 |
|---|---|
| `AzeUI.Info()` | 读取版本、客户端与可用能力 |
| `:Panel(name, width, height, parent)` | 创建可拖动窗口。标题使用返回值的 title 字段 |
| `:ShowPanel(frame)` 和 `:HidePanel(frame, callback)` | 显示与关闭面板，支持缓动 |
| `:Button(parent, text, kind, width, height)` | 常用样式为 normal、primary、danger |
| `:Slider(parent, label, min, max, step, yOffset)` | 带数值反馈的滑块 |
| `:CheckBox(parent, label, checked, x, y)` | 复选框 |
| `:List(parent, width, rows, rowHeight)` 和 `:Row(content, text, index, height, onClick)` | 滚动列表与行 |
| `:Table(parent, options)` | 通过 cols 指定标题与宽度，使用 SetRows 和 ClearRows 更新 |
| `:Bubble(parent, text, anchor, maxWidth)` 和 `:Toast(text, kind)` | 消息气泡与短提示 |

组件依赖游戏原生界面与字体。LibStub 为可选接口，仓库不含第三方 LibStub 本体或游戏素材。本次 TOC 面向时光服 38002。其他客户端请先检查接口和字体再移植。

本项目按 [GPL-3.0-only](LICENSE) 许可免费开放。
