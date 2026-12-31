# 参与 AzeUI

从 main 派生分支，以可复用的单个组件或问题为单位提交 PR。请保留已有调用形式，附一段可运行的示例和在不同界面缩放比例下的脱敏截图。不要提交游戏资源、日志、令牌或无权再分发的代码。

使用 Python 3.10 以上版本进行本地检查。

```sh
python -m pip install "lupa==2.9"
python tests/check.py
python tools/build.py
```

把 AzeUI 和 examples 下的 AzeUIExample 两个目录并列安装，在游戏内输入 `/azeexample` 检查标题、拖动、复选框和预览按钮。模拟测试仅覆盖接口和窗口创建。
