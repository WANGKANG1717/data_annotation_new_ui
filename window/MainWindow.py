# -*- coding: utf-8 -*-
# @Datetime : 2024/1/19 9:33
# @Author   : WANGKANG
# @Email    : 1686617586@qq.com
# @Blog     : 121.41.110.43
# @File     : MainWindow.py
# @brief    : 主窗口
# Copyright 2023 WANGKANG, All Rights Reserved.

import sys

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon, QColor
from PyQt5.QtWidgets import QApplication, QFrame, QHBoxLayout, QVBoxLayout, QStackedWidget, QAction
from qfluentwidgets import FluentIcon as FIF, MSFluentTitleBar, isDarkTheme, TransparentToolButton, IconWidget, \
    RoundMenu, Action, MenuAnimationType, CheckableMenu, MenuIndicatorType, MenuItemDelegate
from qfluentwidgets import (NavigationItemPosition, MSFluentWindow,
                            SubtitleLabel, setFont)

import utils.icons_rc

def handle_global_exception(exc_type, exc_value, exc_traceback):
    # 在此处处理全局异常
    print("全局异常信息：")
    print("异常类型：", exc_type)
    print("异常值：", exc_value)
    print("异常追踪：", exc_traceback.tb_frame)


sys.excepthook = handle_global_exception


class Widget(QFrame):
    
    def __init__(self, text: str, parent=None):
        super().__init__(parent=parent)
        self.label = SubtitleLabel(text, self)
        self.hBoxLayout = QHBoxLayout(self)
        
        setFont(self.label, 24)
        self.label.setAlignment(Qt.AlignCenter)
        self.hBoxLayout.addWidget(self.label, 1, Qt.AlignCenter)
        self.setObjectName(text.replace(' ', '-'))


class TabInterface(QFrame):
    """ Tab interface """
    
    def __init__(self, text: str, icon, objectName, parent=None):
        super().__init__(parent=parent)
        self.iconWidget = IconWidget(icon, self)
        self.label = SubtitleLabel(text, self)
        self.iconWidget.setFixedSize(120, 120)
        
        self.vBoxLayout = QVBoxLayout(self)
        self.vBoxLayout.setAlignment(Qt.AlignCenter)
        self.vBoxLayout.setSpacing(30)
        self.vBoxLayout.addWidget(self.iconWidget, 0, Qt.AlignCenter)
        self.vBoxLayout.addWidget(self.label, 0, Qt.AlignCenter)
        setFont(self.label, 24)
        
        self.setObjectName(objectName)


class CustomTitleBar(MSFluentTitleBar):
    """ Title bar with icon and title """
    
    def __init__(self, parent):
        super().__init__(parent)
        
        # add buttons
        self.toolButtonLayout = QHBoxLayout()
        
        color = QColor(206, 206, 206) if isDarkTheme() else QColor(96, 96, 96)
        self.openButton = TransparentToolButton(FIF.FOLDER.icon(color=color), self)
        self.openButton.setToolTip("打开")
        self.saveButton = TransparentToolButton(FIF.SAVE.icon(color=color), self)
        self.saveButton.setToolTip("保存")
        self.saveAsButton = TransparentToolButton(FIF.SAVE_AS.icon(color=color), self)
        self.saveAsButton.setToolTip("另存为")
        self.closeButton = TransparentToolButton(FIF.CLOSE.icon(color=color), self)
        self.closeButton.setToolTip("关闭")
        self.moreButton = TransparentToolButton(FIF.MENU.icon(color=color), self)
        self.moreButton.setToolTip("更多")
        self.moreButton.clicked.connect(self.showMenuEvent)
        
        self.toolButtonLayout.setContentsMargins(10, 0, 10, 0)
        self.toolButtonLayout.setSpacing(0)
        
        self.toolButtonLayout.addWidget(self.openButton)
        self.toolButtonLayout.addWidget(self.saveButton)
        self.toolButtonLayout.addWidget(self.saveAsButton)
        self.toolButtonLayout.addWidget(self.closeButton)
        self.toolButtonLayout.addWidget(self.moreButton)
        
        self.hBoxLayout.insertLayout(4, self.toolButtonLayout)
    
    def showMenuEvent(self):
        menu = CheckableMenu(parent=self, indicatorType=MenuIndicatorType.RADIO)
        
        # add actions
        menu.addAction(Action(QIcon(":/icons/compare_mode.png"), '中英文对照'))
        menu.addAction(Action(QIcon(":/icons/assist.png"), '辅助标记'))
        menu.actions()[0].setCheckable(True)
        # menu.actions()[0].setChecked(True)
        menu.actions()[1].setCheckable(True)
        # menu.actions()[1].setChecked(True)
        
        # show menu
        # 如果下拉菜单，需要将弹窗置为中间位置
        point = self.mapToGlobal(self.moreButton.pos())
        # print(point)
        point.setX(point.x() - self.moreButton.size().width() // 2)
        point.setY(point.y() + self.moreButton.size().height())
        if point.x() < 0:
            point.setX(0)
        menu.exec(point, aniType=MenuAnimationType.FADE_IN_DROP_DOWN)


class MainWindow(MSFluentWindow):
    def __init__(self):
        super().__init__()
        
        # create sub interface
        self.homeInterface = QStackedWidget(self, objectName='homeInterface')  # 主页
        self.dataAnnoInterface = Widget('Data Annotation', self)  # 数据标注页
        self.previewInterface = Widget('Annotation Preview', self)  # 标注预览页
        self.settingInterface = Widget('Setting', self)  # 设置页
        self.helpInterface = Widget('Help', self)  # 帮助页
        
        self.setTitleBar(CustomTitleBar(self))
        
        self.initNavigation()
        self.initWindow()
    
    def initNavigation(self):
        self.addSubInterface(self.homeInterface, FIF.HOME, '主页', FIF.HOME_FILL)
        self.addSubInterface(self.dataAnnoInterface, QIcon(":/icons/annotation.png"), '标注')
        self.addSubInterface(self.previewInterface, QIcon(":/icons/preview.png"), '预览')
        self.addSubInterface(self.helpInterface, QIcon(":/icons/help.png"), '帮助',
                             position=NavigationItemPosition.BOTTOM)
        self.addSubInterface(self.settingInterface, QIcon(":/icons/setting.png"), '设置',
                             position=NavigationItemPosition.BOTTOM)
        
        self.navigationInterface.setCurrentItem(self.homeInterface.objectName())
    
    def initWindow(self):
        self.resize(900, 700)
        self.setWindowIcon(QIcon(':/icons/logo_wk.ico'))
        self.setWindowTitle('数据标注软件 by WANGKANG')
        
        desktop = QApplication.desktop().availableGeometry()
        w, h = desktop.width(), desktop.height()
        self.move(w // 2 - self.width() // 2, h // 2 - self.height() // 2)
    
    def contextMenuEvent(self, e):
        menu = RoundMenu(parent=self)
        # NOTE: hide the shortcut key
        # menu.view.setItemDelegate(MenuItemDelegate())
        # menu.actions()[0].setCheckable(True)
        # menu.actions()[0].setChecked(True)
        
        # add actions
        menu.addAction(Action(FIF.SAVE, '保存', shortcut='Ctrl+S'))
        menu.addAction(Action(QIcon(":/icons/preview.png"), '预览', shortcut='Ctrl+K'))
        menu.addSeparator()
        menu.addAction(Action(FIF.SEARCH, '搜素', shortcut='Ctrl+F'))
        menu.addSeparator()
        menu.addActions(
            [Action(FIF.SETTING, '设置', shortcut='Ctrl+Q'),
             Action(FIF.HELP, '帮助', shortcut='Ctrl+H')]
        )
        
        # show menu
        point = e.globalPos()
        menu.exec(point, aniType=MenuAnimationType.FADE_IN_DROP_DOWN)
