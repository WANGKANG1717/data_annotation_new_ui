# -*- coding: utf-8 -*-
# @Datetime : 2024/1/22 15:17
# @Author   : WANGKANG
# @Email    : 1686617586@qq.com
# @Blog     :
# @File     : Action_Interface.py
# @brief    : 标注动作
# Copyright 2023 WANGKANG, All Rights Reserved.

import sys

from PyQt5.QtCore import QEasingCurve
from PyQt5.QtWidgets import QWidget, QApplication, QHBoxLayout, QGroupBox
from qfluentwidgets import FlowLayout, ComboBox, BodyLabel


class Action_Interface(QWidget):
    LABELS = ['fluency', 'clarity', 'concise', 'relevance', 'consistency', 'answerability', 'answer_consistency',
              'acceptance']
    
    # 初始化ui
    def __init__(self, parent=None):
        super(Action_Interface, self).__init__(parent)
        
        self.init_ui()
        self.init_signal()
        
        self.setWindowTitle('Action_Interface')
        self.setObjectName("Action_Interface")
    
    def init_ui(self):
        self.resize(1230, 500)
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        groupBox = QGroupBox('评价维度', self)
        groupBox.setStyleSheet("font:11pt \"Microsoft YaHei UI\";")
        
        layout = FlowLayout(needAni=True)
        
        # customize animation
        layout.setAnimation(100, QEasingCurve.OutQuad)
        
        layout.setContentsMargins(9, 9, 0, 0)
        layout.setVerticalSpacing(0)
        layout.setHorizontalSpacing(9)
        
        config = vars(self)
        for label in self.LABELS:
            hlayout = QHBoxLayout()
            hlayout.setContentsMargins(0, 0, 0, 9)
            hlayout.setSpacing(10)
            hlayout.addWidget(BodyLabel(f"{label}:"))
            
            config[f"CheckBox_{label}"] = ComboBox()
            config[f"CheckBox_{label}"].setObjectName(f"CheckBox_{label}")
            config[f"CheckBox_{label}"].addItem("  ")
            config[f"CheckBox_{label}"].addItem("1")
            config[f"CheckBox_{label}"].addItem("2")
            config[f"CheckBox_{label}"].addItem("3")
            hlayout.addWidget(config[f"CheckBox_{label}"])
            
            widget = QWidget()
            widget.setLayout(hlayout)
            
            layout.addWidget(widget)
        
        groupBox.setLayout(layout)
        main_layout.addWidget(groupBox)
        self.setLayout(main_layout)
    
    # 信号与槽的设置
    def init_signal(self):
        pass


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Action_Interface()
    window.show()
    sys.exit(app.exec_())
