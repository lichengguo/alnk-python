#!/usr/bin/env python3
# author:Alnk(李成果)


class Student(object):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __eq__(self, other):
        if self.name == other.name and self.age == other.age:
            return True


tom = Student('tom', 34)
jerry = Student('tom', 34)

# __eq__ 方法注释就为False，否则为True
print(tom == jerry)
