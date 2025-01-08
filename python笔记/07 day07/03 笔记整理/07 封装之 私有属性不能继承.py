#!/usr/bin/env python3
# author:Alnk(李成果)
# 私有属性不能继承


class A:
    __x = 100  # 类私有属性
    y = 200    # 类一般属性

    def __init__(self):
        self.__name = "alnk"
        self.age = 14


class B(A):
    z = 300


b = B()

# 类一般属性的继承
print(b.z)  # 300
print(b.y)  # 200

# 类私有属性不能继承
# print(b.__x)    # 报错 AttributeError: 'B' object has no attribute '__x'

# 当然有其他方法也可以访问
print(b._A__x)    # 100 不建议这么做
print("-------------- 1 ---------------------")


# 实例一般属性的继承
print(b.age)  # 14

# 实例私有属性不能继承
# print(b.__name)  # 报错 AttributeError: 'B' object has no attribute '__name'

# 当然有其他方法也可以访问
print(b._A__name)  # alnk 不建议这么做
