#!/usr/bin/env python3
# author: Alnk(李成果)
# 类属性的私有化
# 私有属性不仅适用于实例属性，也适用于类属性


# 一般类 属性\变量
class Parent(object):
    x = 100  # 一般类 属性\变量

    def f1(self):
        pass


p1 = Parent()       # 实例化
print(p1.x)         # 100
print(p1.__dict__)  # {} 这里空字典的原因是：实例空间没有实例属性

# 类对象
print(Parent.x)  # 100 类属性
print(Parent.__dict__)  # {..., 'x': 100, 'f1': <function Parent.f1 at 0x7fa1c92eca60>, ...}
print("----------------- 1 ----------------")


# 类 属性\变量 的私有化
class Parent(object):
    __x = 100

    def f1(self):
        pass


p1 = Parent()
# print(p1.__x)  # 类私有属性，外部不能直接访问
# print(Parent.__x)  # 类私有属性，外部不能直接访问
print(Parent.__dict__)  # {'_Parent__x': 100, 'f1': <function Parent.f1 at 0x7f9ed82e19d8>,}

# 可以通过这种方法访问，但是强烈建议不要这么使用
print(Parent._Parent__x)  # 100
print(Parent.__dict__["_Parent__x"])  # 100
