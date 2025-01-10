#!/usr/bin/env python3
# author: Alnk(李成果)


# getattr
class Animal(object):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __getattr__(self, item):
        print('getattr', item)
        return '对象没有%s属性' % item


# __getattr__
# 如果属性查找在实例以及对应的类中（通过__dict__)失败
# 那么会调用到类的__getattr__函数
# 如果没有定义这个函数，那么抛出 AttributeError 异常
# 由此可见 __getattr__ 是作用于属性查找的最后一步，兜底
# 当使用点号获取实例属性时，如果属性不存在就自动调用__getattr__方法
tom = Animal('tom', 55)
print(tom.age)  # 55

# 实例中没有gender属性，所以调用__getattr__方法
print(tom.gender)
print("------------ 1 ------------------------")
# 输出结果
# getattr gender
# 对象没有gender属性


# setattr
class Animal(object):
    def __init__(self, name, age):
        self.name = name           # object类一定会有__setattr__方法
        self.age = age             # 注意: 初始化的时候会调用 __setattr__(self, key, value) 进行赋值

    def __setattr__(self, key, value):
        # 打印日志
        print("空间地址%s为%s属性赋值%s" % (self, key, value))
        super().__setattr__(key, value)  # 继承父类的__setattr__ 方法


# __setattr__
# 当类实例化时，会调用 __init__ 方法，__init__ 方法设置属性的时候会调用 __setattr__
tom = Animal('tom', 55)
# 输出结果
# 空间地址<__main__.Animal object at 0x7f9e08af2cc0>为name属性赋值tom
# 空间地址<__main__.Animal object at 0x7f9e08af2cc0>为age属性赋值55

tom.name = 'lisa'  # 空间地址<__main__.Animal object at 0x7f9a362e7c88>为name属性赋值lisa
print(tom.name)    # lisa


# tom = Animal('tom', 55)
# 类实例化的过程：
# 1. __new__: 开辟内存空间,传递空间地址给 __init__
# 2.__init__: 接收 __new__ 传递过来的空间地址，并且进行赋值操作
# 3.__setattr__: 接收 __init__ 的赋值，在内存中进行赋值
