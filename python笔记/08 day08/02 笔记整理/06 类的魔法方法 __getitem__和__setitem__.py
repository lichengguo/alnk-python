#!/usr/bin/env python3
# author: Alnk(李成果)


class Animal(object):
    gender = 'male'

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __getitem__(self, item):
        print('getitem被调用')
        print('大量的业务逻辑代码...')
        # 下面第二个return的写法更好，避免程序报错
        # return self.__dict__[item]      # 如果找不到item变量，程序报错
        return getattr(self, item, None)  # 如果找不到item变量，则返回None

    def __setitem__(self, key, value):
        print('__setitem__ 被调用')
        self.__dict__[key] = value

    def __delitem__(self, key):
        print('__delitem__被调用')
        del self.__dict__[key]


# __getitem__(self, item) 返回键对应的值
# 调用一个属性前，加自己的业务逻辑等
# 调用属性 必须要使用 tom["name"] 这种方法调用才会触发 __getitem__ 方法
tom = Animal('tom', 18)
print(tom['name'])
print("------------- 1 --------------------")
# 输出结果如下
# getitem被调用
# 大量的业务逻辑代码...
# tom

print(tom.name)  # 没有触发 __getitem__
print("------------- 2 --------------------")

print(tom['age'])  # tom.age
print("------------- 3 --------------------")

print(tom['gender'])  # tom.gender
print("------------- 4 --------------------")

print(tom['job'])  # tom.job
print("------------- 5 --------------------")


# __setitem__(self, key, value): 设置给定键的值
jerry = Animal('jerry', 19)
jerry['job'] = 'IT'      # __setitem__ 被调用
jerry['gender'] = 'F'   # __setitem__ 被调用
print("------------- 6 --------------------")

print(jerry['job'])
print(jerry.__dict__)    # {'name': 'jerry', 'age': 19, 'job': 'IT', 'gender': 'F'}
print("------------- 7 --------------------")


# __delitem__:删除给定键对应的元素
tom = Animal('tom', 19)
print(tom.__dict__)  # {'name': 'tom', 'age': 19}

del tom['name']  # __delitem__被调用

print(tom['name'])
# getitem被调用
# 大量的业务逻辑代码...
# None

print(tom.__dict__)  # {'age': 34}
