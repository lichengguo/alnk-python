#!/usr/bin/env python3
# author: Alnk(李成果)

# 实例方法:             涉及到实例变量的时候使用
# 类方法classmethod:    涉及到类变量的时候使用
# 静态方法staticmethod: 不涉及到类变量和实例变量的时候使用


class Student(object):
    school = '清华大学'

    def __init__(self, name, age):
        self.name = name
        self.age = age

    # 一般方法
    def run(self):
        print('%s is running... ' % self.name)

    # 类方法
    @classmethod
    def foo(cls):
        print('学校名称:%s' % cls.school)

    # 静态方法
    @staticmethod
    def calculation(x, y):  # 没有self了
        return x * y


tom = Student('tom', 26)

# 一 调用静态方法
# 1，实例调用静态方法
ret = tom.calculation(2, 8)
print(ret)

# 2，类调用静态方法
ret1 = Student.calculation(3, 6)  # 不需要传入self了
print(ret1)
print("---------------- 1 ----------------------")

# 二 调用类方法
Student.foo()
tom.foo()
print("---------------- 2 ----------------------")

# 三 调用一般方法
tom.run()
# Student.run()  # TypeError: run() missing 1 required positional argument: 'self'
