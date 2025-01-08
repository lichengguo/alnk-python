#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
"""
# @Author: Alnk(李成果)
# @Email: 1029612787@qq.com
# @Date: 2021/4/22 3:04 下午
"""

# __init__ 初始化方法


class Animal(object):

    def __init__(self):
        """初始化方法"""
        print("我在类的实例化的时候自动执行")
        print("创建数据库连接...")
        print("程序开始启动...")


a = Animal()
# 打印结果
# 我在类的实例化的时候自动执行
# 创建数据库连接...
# 程序开始启动...
