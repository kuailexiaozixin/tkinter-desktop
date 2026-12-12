# -*- coding: utf-8 -*-
"""一键启动 59de44955ebd/PyNotepad（纯 Win32 原生记事本克隆）。

上游 https://github.com/59de44955ebd/PyNotepad，本目录 vendored 其源码。
纯标准库 + ctypes，零第三方依赖；仅 Windows（依赖系统 DLL）。
"""
import os, runpy, sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
os.chdir(HERE)

# 上游入口 main.py 以 `App(...).run()` 启动消息循环；runpy 直接执行它。
sys.argv = [os.path.join(HERE, "main.py")] + sys.argv[1:]
runpy.run_path(os.path.join(HERE, "main.py"), run_name="__main__")
