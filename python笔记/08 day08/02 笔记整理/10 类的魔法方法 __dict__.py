#!/usr/bin/env python3
# author:Alnk(李成果)


class Dog(object):
    x = 100

    @classmethod
    def speak(cls):
        print("来 请开始你的表演")

    def __init__(self, name):
        self.name = name

    def talk(self):
        print('%s is wang wang wang ' % self.name)


# 通过类调用，以字典形式打印类中的所有方法和属性，不包括实例属性
print(Dog.__dict__)
"""
{
    'x': 100, 
    'speak': <classmethod object at 0x7f8ed2aba278>, 
    '__init__': <function Dog.__init__ at 0x7f8ed2ae19d8>, 
    'talk': <function Dog.talk at 0x7f8ed2ae18c8>,
}
"""

# 只打印实例属性，不包括类属性
d = Dog('tom')
print(d.__dict__)  # {'name': 'tom'}
