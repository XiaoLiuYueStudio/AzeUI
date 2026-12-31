-- SPDX-License-Identifier: GPL-3.0-only
local ui=AzeUI
local f=ui:Panel("AzeUIExampleWindow",360,210)
f.title:SetText("艾泽工坊 · 示例")
local toggle=ui:CheckBox(f,"显示提示",true,18,-54)
local button=ui:Button(f,"预览","primary",96,26)
button:SetPoint("BOTTOM",f,"BOTTOM",0,24)
button:SetScript("OnClick",function()
    if toggle:GetChecked() then ui:Toast("已启用提示","success") end
end)
f:Hide()
SLASH_AZEUIEXAMPLE1="/azeexample"
SlashCmdList.AZEUIEXAMPLE=function() ui:ShowPanel(f) end
