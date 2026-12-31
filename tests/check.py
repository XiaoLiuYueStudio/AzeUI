from pathlib import Path
from lupa.lua51 import LuaRuntime
root=Path(__file__).resolve().parents[1]
for bridge in (False,True):
    vm=LuaRuntime()
    vm.execute((root/'tests/wow.lua').read_text('utf8'))
    if bridge:
        vm.execute("LibStub=setmetatable({NewLibrary=function() return {} end},{__call=function() end})")
    for folder in (root/'AzeUI',root/'examples/AzeUIExample'):
        ns=vm.table()
        for file in (folder/(folder.name+'.toc')).read_text('utf8').splitlines():
            if file.endswith('.lua'):
                vm.execute((folder/file.replace('\\','/')).read_text('utf8'),folder.name,ns,name=file)
    vm.execute("""
      assert(AzeUI.Info().version=='0.3.0')
      assert(AzeUI.Info().viaLibStub==(...))
      assert(AzeUIExampleWindow.title:GetText()=='艾泽工坊 · 示例')
      assert(not AzeUIExampleWindow:IsShown())
      for name in ('Panel Button CheckBox List Row Table Bubble Slider Toast ShowPanel HidePanel'):gmatch('%S+') do
        assert(type(AzeUI[name])=='function',name)
      end
    """,bridge)
print('PASS standalone UI + optional bridge')
