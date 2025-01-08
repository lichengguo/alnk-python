#!/usr/bin/env python3
# author: Alnk(李成果)
# 反射
# hasattr getattr setattr delattr


class Animal(object):
    gender = 'male'

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def foo(self):
        print('foo...')


# hasattr: 判断一个对象中有没有某种方法或属性
tom = Animal('tom', 34)
ret = hasattr(tom, 'name')  # 判断tom这个对象是否有name这个属性或者方法，等价与tom.name 如果有返回True，否则False
print(ret)   # True
ret2 = hasattr(tom, 'gender')
print(ret2)  # True
ret3 = hasattr(tom, 'run')
print(ret3)  # False
print("---------------- 1 ------------------------------")


# getattr: 获取对象中的某种属性或方法
tom = Animal('tom', 34)
ret = getattr(tom, 'name')  # 如果name存在并且为属性，则返回属性对应的值，等价于tom.name
print(ret)   # tom

ret2 = getattr(tom, 'foo')  # 如果foo存在并且为方法，则返回内存地址，等价与tom.foo
print(ret2)  # <bound method Animal.foo of <__main__.Animal object at 0x7fdd2c2f2e10>>
ret2()       # foo... tom.foo()

ret3 = getattr(tom, 'run', None)  # 如果run不存在则返回None，不设置None的话，直接报错
print(ret3)
# ret4 = getattr(tom, 'run')  # AttributeError: 'Animal' object has no attribute 'run'
print("---------------- 2 ------------------------------")


# hasattr 和 getattr 组合使用（常用的）
tom = Animal('tom', 34)
if hasattr(tom, 'name'):
    ret = getattr(tom, 'name')
    print(ret)  # tom
else:
    print('没有该方法或者属性')

if hasattr(tom, "foo"):
    f = getattr(tom, "foo")
    f()  # foo...
else:
    print("没有该方法或者属性")
print("---------------- 3 ------------------------------")


# setattr: 增加或者修改一个属性或者方法
# 增加一个属性
tom = Animal('tom', 34)
print(tom.__dict__)        # {'name': 'tom', 'age': 34}
setattr(tom, 'job', 'IT')  # 在tom的实例对象空间新增加一个属性
print(tom.__dict__)        # {'name': 'tom', 'age': 34, 'job': 'IT'}

print(getattr(tom, 'job'))  # IT
print(tom.job)              # IT
print("---------------- 4 ------------------------------")

# 修改一个属性
print(tom.age)                 # 34
setattr(tom, 'age', 1000)
print(tom.age)                 # 1000
print("---------------- 5 ------------------------------")


# 增加一个方法
def bar():
    print('bar...')


setattr(tom, 'bar', bar)
tom.bar()
print(tom.__dict__)  # {'name': 'tom', 'age': 1000, 'job': 'IT', 'bar': <function bar at 0x7fd654dc6ea0>}
print("---------------- 6 ------------------------------")


# delattr：删除一个属性
tom = Animal('tom', 34)
print(tom.__dict__)  # {'name': 'tom', 'age': 34}
delattr(tom, 'age')
print(tom.__dict__)  # {'name': 'tom'}
# 报错
# print(tom.age)  # AttributeError: 'Animal' object has no attribute 'age'
print("---------------- 7 ------------------------------")


# 基于字典的映射分发方式
# def check():
#     print('check...')
# def pay():
#     print('pay...')
# def withdraw():
#     print('withdraw...')
# data={
#     "check": check,
#     "pay": pay,
#     "withdraw": withdraw,
# }
# while 1:
#     for i in data.keys():
#         print(i)
#     action = input('>>>:')
#     data[action]()


# 反射的应用
# 基于反射的分发
class Atm(object):
    option_lis = [
        ('check', '检查'),
        ('pay', '支付'),
        ('withdraw', '提现'),
        ('login_out', '退出'),
    ]

    def check(self):
        print('check...')

    def pay(self):
        print('pay...')

    def withdraw(self):
        print('withdraw...')

    def login_out(self):
        exit()

    def view(self):
        while 1:
            for k, i in enumerate(self.option_lis, 1):
                print(k, i[1])
            action = int(input('请输入编号>>:'))
            if 0 <= (action - 1) < len(self.option_lis):
                if hasattr(self, self.option_lis[action - 1][0]):
                    getattr(self, self.option_lis[action - 1][0])()
                else:
                    print('不存在该方法或者属性')
            else:
                print('编号有误')


a = Atm()
a.view()
