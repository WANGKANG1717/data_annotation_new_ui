# -*- coding: utf-8 -*-
# @Datetime : 2024/1/22 14:51
# @Author   : WANGKANG
# @Email    : 1686617586@qq.com
# @Blog     :
# @File     : Setting_Interface.py
# @brief    : 设置接口
# Copyright 2023 WANGKANG, All Rights Reserved.

import sys
from PyQt5.QtWidgets import QWidget, QApplication
from utils.Ui_Setting import Ui_Form

class Setting_Interface(QWidget, Ui_Form):
    # 初始化ui
    def __init__(self, parent=None):
        super(Setting_Interface, self).__init__(parent)

        self.setupUi(self)
        self.init_signal()

        self.setWindowTitle('Setting_Interface')
        self.setObjectName("Setting_Interface")


    # 信号与槽的设置
    def init_signal(self):
        pass


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Setting_Interface()
    window.show()
    sys.exit(app.exec_())
