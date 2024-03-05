# -*- coding: utf-8 -*-
# @Datetime : 2024/1/22 14:29
# @Author   : WANGKANG
# @Email    : 1686617586@qq.com
# @Blog     :
# @File     : DataAnnotation.py
# @brief    : 封装一个数据标注类
# Copyright 2023 WANGKANG, All Rights Reserved.


import sys

from PyQt5.QtWidgets import *

from window.interface.Action_Interface import Action_Interface
from window.interface.Next_pre_Interface import Next_pre_Interface
from window.interface.Show_P_Interface import Show_P_Interface
from window.interface.Show_Q_Interface import Show_Q_Interface
from window.interface.Show_A_Interface import Show_A_Interface


class DataAnnotation(QWidget):
    # 初始化ui
    def __init__(self, parent=None):
        super(DataAnnotation, self).__init__(parent)
        self.show_Q_Interface = None
        self.show_P_Interface = None
        self.show_A_Interface = None
        self.next_pre_Interface = None
        self.action_Interface = None

        self.init_ui()
        self.init_signal()

        self.setWindowTitle('DataAnnotation')
        self.setObjectName('DataAnnotation')

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(9, 9, 9, 9)  # 设置边距为0
        layout.setSpacing(0)  # 设置间距为0

        self.show_Q_Interface = Show_Q_Interface(self)
        self.show_P_Interface = Show_P_Interface(self)
        self.show_A_Interface = Show_A_Interface(self)
        self.action_Interface = Action_Interface(self)
        self.next_pre_Interface = Next_pre_Interface(self)

        layout.addWidget(self.show_P_Interface)
        layout.addWidget(self.show_Q_Interface)
        layout.addWidget(self.show_A_Interface)
        layout.addWidget(self.action_Interface)
        layout.addWidget(self.next_pre_Interface)

        self.setLayout(layout)

    # 信号与槽的设置
    def init_signal(self):
        pass


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = DataAnnotation()
    window.show()
    sys.exit(app.exec_())
