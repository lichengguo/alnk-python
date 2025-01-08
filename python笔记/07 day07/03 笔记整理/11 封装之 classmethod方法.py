#!/usr/bin/env python3
# author:Alnk(李成果)
# classmethod 修饰符对应的函数不需要实例化，不需要 self 参数
# 但第一个参数需要是表示自身类的 cls 参数，可以来调用类的属性，类的方法，实例化对象等


class Student(object):
    school = '清华大学'

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def run(self):
        print('%s is running... ' % self.name)

    @classmethod  # 类方法
    def foo(cls):
        print(cls)                     # 和 Student 的内存地址相同
        print('cls', id(cls))          # 是同一个内存地址
        print("student", id(Student))  # 是同一个内存地址
        print('学校名称:%s' % cls.school)


# 实例方法是由实例对象调用的,不能直接由类调用
tom = Student('tom', 23)
jerry = Student('jerry', 24)
tom.run()
jerry.run()
# Student.run()  # TypeError: run() missing 1 required positional argument: 'self'
print("------------- 1 -------------------")


# 类方法，可以直接由类调用
Student.foo()
print("------------- 2 -------------------")

# 当然，实例也可以调用类方法
tom.foo()
