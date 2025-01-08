#!/usr/bin/env python3
# author: Alnk(李成果)
# 打印类的任何 实例 对象，都返回 __str__ 的返回值
# 注意: 返回值必须是字符串


class Animal(object):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        """打印类的任何实例对象，都返回 __str__ 的返回值"""
        # return self.name  # 返回值必须是字符串
        return "姓名：%s，年龄：%s" % (self.name, str(self.age))


t = Animal('tom', 18)
j = Animal('jerry', 28)
print(t)       # 姓名：tom，年龄：18
print(j)       # 姓名：jerry，年龄：28
print(t.name)  # tom

# 当注释掉自定义的 __str__ 方法以后，会有如下返回
# print(t)  # <__main__.Animal object at 0x7f96fe9c5278>
# print(j)  # <__main__.Animal object at 0x7f96fe9c5358>
