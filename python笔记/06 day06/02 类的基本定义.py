#!/usr/bin/env python3
# author: Alnk(李成果)

"""
类的基本结构

class 类名：
    x=10  # 类变量

    def __init__(self, name): # 初始化方法 或 构造函数
        self.name = name      # 实例的属性，实例变量

    def run(self):            # 普通的实例方法
        pass
"""


# 类
# 类变量
#
# 类的实例
# 类的实例的变量
# 类的实例的方法


class Dog:  # 类名首字母大写
    def __init__(self, name, age, sex):  # 注意这里的self就是类的实例对象，此处的self就是Dog('tom', 40, '男')的内存地址或类的实例对象
        self.name = name  # 实例的变量
        self.age = age
        self.sex = sex


tom = Dog('tom', 40, '男')  # 类的实例化
print(tom)     # <__main__.Dog object at 0x0000000002229518>  内存地址。tom叫做实例对象
print("------------- 1 ----------------")


jerry = Dog("jerry", 22, "母")  # 类的实例化
print(jerry)     # <__main__.Dog object at 0x00000000026F9CC0>
print("------------- 2 ----------------")
"""
jerry = Dog("jerry", 22, "母")
实例化的过程：
    1 开辟一块内存空间，假如内存地址0x00000000026F9CC0
    2 执行Dog类的__init__方法，注意，self参数是内存地址0x00000000026F9CC0的内存空间
    3 将实例变量赋值给jerry变量
"""

# 类的实例的变量/属性  增删改查
# 增
tom.gf = '如花'
print(tom.gf)
print("------------- 3 ----------------")

# 删
# del jerry.name
# print(jerry.name)  # 会报错 AttributeError: 'Dog' object has no attribute 'name'

# 改
tom.name = '小李子'
print(tom.name)
print(jerry.name)
print("------------- 4 ----------------")

# 查
print(tom.name)
print(tom.sex)
print(tom.age)
print(jerry.name)
print(jerry.sex)
print(jerry.age)
print("------------- 5 ----------------")


# 类实例对象的名称空间
print(tom.__dict__)  # {'name': '小李子', 'age': 40, 'sex': '男', 'gf': '如花'}
