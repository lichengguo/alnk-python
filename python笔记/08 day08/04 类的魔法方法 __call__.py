#!/usr/bin/env python3
# author: Alnk(李成果)

# __call__
# 只要可以调用的类，内部一定有 __call__ 方法，如果没有则不能调用

# Python中万物都可称为对象，但对象与对象之间也有差别
# 对象有 可被调用对象 和 不可被调用对象 之分
# Python 中，凡是可以将 () 直接应用到自身并执行，都称为可调用对象
# 当一个对象为可被调用对象时，callable(object)返回为True，否则为False：
# 实例是不可以被调用的,但是通过 __call__ 方法可以让实例可以调用


class Animal(object):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def foo(self):
        print('foo...')


# callable: 判断一个对象是否可以调用
tom = Animal("tom", 12)
print(callable(tom.foo))       # True  tom.foo()     可以调用
print(callable(Animal.foo))    # True  Animal.foo()  可以调用
print(callable(tom))           # False tom()         不能调用
# tom()  # 报错


# 在上面的类中增加 __call__ 方法
class Animal(object):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def foo(self):
        print('foo...')

    def __call__(self, *args, **kwargs):
        """增加__call__方法，保证了类的实例可以被调用"""
        print('i am call...')


t = Animal("tom", 18)
print(callable(t))  # True 可以调用了
t()  # i am call...
