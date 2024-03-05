# -*- coding: utf-8 -*-
# @Datetime : 2024/1/22 14:52
# @Author   : WANGKANG
# @Email    : 1686617586@qq.com
# @Blog     :
# @File     : Next_pre_Interface.py
# @brief    : 翻页接口
# Copyright 2023 WANGKANG, All Rights Reserved.

import sys
from PyQt5.QtWidgets import QWidget, QApplication
from utils.Ui_Next_Pre import Ui_Form

class Next_pre_Interface(QWidget, Ui_Form):
    # 初始化ui
    def __init__(self, parent=None):
        super(Next_pre_Interface, self).__init__(parent)

        self.setupUi(self)
        self.init_signal()

        self.setWindowTitle('Next_pre_Interface')
        self.setObjectName("Next_pre_Interface")


    # 信号与槽的设置
    def init_signal(self):
        pass


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Next_pre_Interface()
    window.show()
    sys.exit(app.exec_())
