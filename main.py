# -*- coding: utf-8 -*-
# @Datetime : 2023-12-08 15:59:37
# @Author   : WANGKANG
# @Email    : 1686617586@qq.com
# @Blog     : 121.41.110.43
# @File     : main.py
# @brief    : 数据标注软件
# Copyright 2023 WANGKANG, All Rights Reserved.

import os
import sys
import tempfile

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication
from qfluentwidgets import setTheme, Theme

from window.MainWindow import MainWindow


def remove_splash_screen():
    if "NUITKA_ONEFILE_PARENT" in os.environ:
        splash_filename = os.path.join(
            tempfile.gettempdir(),
            "onefile_%d_splash_feedback.tmp" % int(os.environ["NUITKA_ONEFILE_PARENT"]),
        )
        
        if os.path.exists(splash_filename):
            os.unlink(splash_filename)
    
    print("Splash Screen has been removed")


if __name__ == '__main__':
    remove_splash_screen()
    
    QApplication.setHighDpiScaleFactorRoundingPolicy(Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps)
    
    # setTheme(Theme.DARK)
    
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    app.exec_()
