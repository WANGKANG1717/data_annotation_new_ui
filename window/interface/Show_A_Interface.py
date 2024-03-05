# -*- coding: utf-8 -*-
# @Datetime : 2024/1/23 10:43
# @Author   : WANGKANG
# @Email    : 1686617586@qq.com
# @Blog     :
# @File     : Show_A_Interface.py
# @brief    : 展示答案接口
# Copyright 2023 WANGKANG, All Rights Reserved.
import sys
from PyQt5.QtWidgets import QWidget, QApplication
from utils.Ui_Show_A import Ui_Form


class Show_A_Interface(QWidget, Ui_Form):
    # 初始化ui
    def __init__(self, parent=None):
        super(Show_A_Interface, self).__init__(parent)
        
        self.setupUi(self)
        self.init_signal()
        
        self.setWindowTitle('Show_A_Interface')
        self.setObjectName("Show_A_Interface")
        
        # self.setFixedHeight(170)
    
    # 信号与槽的设置
    def init_signal(self):
        pass


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Show_A_Interface()
    window.show()
    sys.exit(app.exec_())
