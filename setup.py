# -*- coding: utf-8 -*-
# @Date     : 2023-12-10 22:33:49
# @Author   : WangKang
# @Email    : 1686617586@qq.com
# @Filepath : setup.py
# @Brief    : nuitka打包插件
# Copyright 2023 WANGKANG, All Rights Reserved.

import os
import sys


def comfirm_options():
    while True:
        confirm = input("是否继续？ y/n: ")
        if confirm.lower() == "n":
            sys.exit(0)
        elif confirm.lower() == "y":
            return


nuitka_command_options = [
    "nuitka",
    "--clang",  # 指定编译器
    "--standalone",  # 独立打包模式
    "--onefile",  # 单文件模式
    "--onefile-windows-splash-screen-image=./resource/start_wk.png",  # 启动画面
    "--output-dir=out",
    "--remove-output",
    "--include-package=openpyxl.cell",  # 如果用到了pandas，必须要手动包含这个包
    "--enable-plugin=pyqt5,upx",  # pyqt打包插件
    "--disable-console",  # 禁用控制台
    "--windows-uac-admin",  # 强制管理员权限
    "--show-memory",  # 展示内存使用情况
    "--report=./nuitka_report.xml",  # 打包报告
    "--windows-icon-from-ico=./resource/logo_wk.ico",  # 图标
    ###### 指定输出位置 ######
    "--force-stdout-spec=./out.txt",
    "--force-stderr-spec=./err.txt",
    ###### 文件版本信息 ######
    "--company-name=WANGKANG",
    "--product-name=数据标注软件_new_v2.0",
    "--product-version=1.3.0.0",
    "--file-version=1.0.0.0",
    "--file-description=数据标注软件_v2.0",
    '--copyright="Copyright 2023 WANGKANG,All Rights Reserved."',
    "main.py",
]

command = " ".join(nuitka_command_options)
print(command)

comfirm_options()

os.system(command)
