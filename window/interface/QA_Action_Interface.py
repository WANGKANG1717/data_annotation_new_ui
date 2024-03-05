# -*- coding: utf-8 -*-
# @Datetime : 2024/1/22 16:55
# @Author   : WANGKANG
# @Email    : 1686617586@qq.com
# @Blog     :
# @File     : QA_Action_Interface.py
# @brief    : 展示问题-答案-标注接口
# Copyright 2023 WANGKANG, All Rights Reserved.

import sys

from PyQt5.QtCore import Qt, QEasingCurve, QLine
from PyQt5.QtWidgets import QApplication, QVBoxLayout, QWidget, QFrame
from qfluentwidgets import SmoothScrollArea

from window.interface.Show_A_Interface import Show_A_Interface
from window.interface.Show_Q_Interface import Show_Q_Interface
from window.interface.Action_Interface import Action_Interface


class QA_Action_Interface(SmoothScrollArea):
    # 初始化ui
    def __init__(self, list_Q: list[str] = None, list_A: list[str] = None, parent=None):
        super(QA_Action_Interface, self).__init__(parent)

        self.init_ui()
        self.init_signal()

        self.setWindowTitle('QA_Action_Interface')
        self.setObjectName("QA_Action_Interface")

    def init_ui(self):
        # 设置动画
        self.setScrollAnimation(Qt.Vertical, 100, QEasingCurve.InCurve)
        # 设置滑动区域内部组件自适应窗口大小
        self.setWidgetResizable(True)

        # 主组件
        main_widget = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)

        for i in range(10):
            if i>0:
                self.addLine(layout)
            # 创建需要的组件
            show_Q_Interface = Show_Q_Interface()
            show_A_Interface = Show_A_Interface()
            action_Interface = Action_Interface()

            layout.addWidget(show_Q_Interface)
            layout.addWidget(show_A_Interface)
            layout.addWidget(action_Interface)

        main_widget.setLayout(layout)
        self.setWidget(main_widget)

    def addLine(self, layout):
        # 创建水平分隔线
        horizontal_line = QFrame()
        horizontal_line.setFrameShape(QFrame.HLine)
        horizontal_line.setFrameShadow(QFrame.Sunken)
        # 设置样式表
        horizontal_line.setStyleSheet("QFrame { border: 2px solid black; }")  # 设置线条宽度为1像素

        layout.addWidget(horizontal_line)

    # 信号与槽的设置
    def init_signal(self):
        pass


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = QA_Action_Interface()
    window.show()
    sys.exit(app.exec_())
