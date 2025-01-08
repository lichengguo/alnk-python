#!/usr/bin/env python3
# author: Alnk(李成果)

# __方法 :  私有方法
# __方法__: 魔法方法


class Animal(object):
    def __new__(cls, *args, **kwargs):  # 构造方法
        print('这是一个构造方法')
        addr = super().__new__(cls)     # 开辟一块内存空间
        print('addr', addr)
        return addr  # 一定要return，addr会传到 __init__ 方法中的self

    def __init__(self, name, age):  # 初始化方法
        print('这是一个初始化方法')
        print('self', self)  # 这个self就是 __new__ 中的addr
        self.name = name
        self.age = age


tom = Animal('tom', 18)
# 实例化的时候，输出结果如下
# 这是一个构造方法
# addr <__main__.Animal object at 0x7fb2872e7c18>
# 这是一个初始化方法
# self <__main__.Animal object at 0x7fb2872e7c18>

# tom = Animal('tom', 18)
# 1. __new__ 方法获得内存空间地址
# 2. 将空间地址作为第一个参数传给 __init__ ，完成实例空间赋值属性的过程
print("----------------- 1 ------------------------------")


# 应用场景
# 一般类
class Dog(object):
    name = "小明"


# 实例化两次，产生不同的内存地址，等于开辟了两块内存空间
t = Dog()
jerry = Dog()
print('tom', id(t))        # 140290412195008
print('jerry', id(jerry))  # 140290412194952
t.name = "小红"
print(t.name, jerry.name)  # 小红 小明
print("----------------- 2 ------------------------------")


# 单例模式: 一个类只能实例化一个对象 例如配置文件类，只需加载一次，节省资源
class Config(object):
    """配置文件类"""
    file_path = ''
    data = 'mysql'
    app = 'LOL'
    _instance = None  # 标记位

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super().__new__(cls)    # 会开辟一块内存空间
            # print("_instance", cls._instance)     # _instance <__main__.Config object at 0x7fc1762e7f98>
        return cls._instance


# 实例化两次，产生相同的内存地址，等同于只开辟了一块内存空间
cf1 = Config()
cf2 = Config()
print('cf1', id(cf1))  # 140669493346088
print('cf2', id(cf2))  # 140669493346088
cf1.app = "CF"
print(cf1.app, cf2.app)  # CF CF

# 第一次实例化时，由于此时标记位 _instance = None，所以程序会走if判断，会开辟一块内存空间并且赋值给 _instance
# 第二次以及以后的实例化时，此时的标记位 _instance 已经不为None，所以会直接返回第一次开辟的内存空间
