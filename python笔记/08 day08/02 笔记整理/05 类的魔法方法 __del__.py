#!/usr/bin/env python3
# author:Alnk(李成果)

# 析构方法：__del__
# 在程序结束，或者类在内存中被删除的时候，就会执行 __del__ 方法
# python 垃圾回收机制：任何对象在执行过程中失去了指引，则被回收

import time


class Animal(object):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def foo(self):
        print('foo...')

    def __del__(self):
        print('我是析构方法...')
        print("断开与数据库连接...")
        print("保存文件...")


# 会等待5s，程序结束，然后执行 __del__ 析构方法
# tom = Animal('tom', 34)
# time.sleep(5)
"""
# 输出结果
# 我是析构方法...
# 断开与数据库连接...
# 保存文件...
"""


# 会先执行 __del__ 析构方法，然后等待5s 程序结束
tom = Animal('tom', 34)
del tom
time.sleep(5)


# 应用场景
# 例如：关闭数据库连接，关闭文件连接等
