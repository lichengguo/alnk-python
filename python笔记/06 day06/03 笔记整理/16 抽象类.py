#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
"""
# @Author: Alnk(李成果)
# @Email: 1029612787@qq.com
# @Date: 2021/4/20 4:07 下午
"""

import abc

# 有时，我们抽象出一个基类，知道要有哪些方法，但只是抽象方法，并不实现功能，只能继承，而不能被实例化，但子类必须要实现该方法
class Foo(abc.ABC):
    @abc.abstractmethod
    def fun_test(self):
        pass

    def test(self):
        pass

# a = Foo()  # 此时实例化报错 TypeError: Can't instantiate abstract class Foo with abstract methods fun


# 下面子类继承该方法
class Sub_foo(Foo):

    def f(self):
        print("in sub_foo")

# 此时实例化仍然报错，因为没有实现父类中的方法fun_test
# TypeError: Can't instantiate abstract class Sub_foo with abstract methods fun
# c = Sub_foo()


# 在子类中实现父类必须实现的方法 fun_test
class Son_foo(Foo):

    def fun_test(self):
        print("in son_foo")


s = Son_foo()
s.fun_test()  # in son_foo

# 此时实例化 Foo 类，仍然报错
# 因为抽象基类只能继承而不能实例化，子类要实例化必须先实现父类 @abc.abstractmethod 装饰的方法
# f = Foo()
