# -*- coding: utf-8 -*-
"""一键启动 Familyye/PyNotepad（tkinter 文本编辑器）。

上游 https://github.com/Familyye/PyNotepad，本目录 vendored 其 pynotepad.pyw。
核心零第三方依赖；windnd / chardet 为可选增强（有则自动启用）。
"""
import os, runpy, sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
os.chdir(HERE)

# 上游入口是 .pyw 后缀；runpy 直接执行，保持与双击 .pyw 一致的行为。
sys.argv = [os.path.join(HERE, "pynotepad.pyw")] + sys.argv[1:]
runpy.run_path(os.path.join(HERE, "pynotepad.pyw"), run_name="__main__")
