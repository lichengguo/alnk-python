#!/usr/bin/env python3
# author:Alnk(李成果)

"""
# 面向过程编程
s1 = 'hello jerry'
count = 0
for i in s1:
    count += 1
print(count)

l1 = [1, 2, 3, 4, 5]
count = 0
for i in l1:
    count += 1
print(count)

# 缺点：
# 1，代码重复太多。
# 2，代码的可读性差。
"""


# 函数的初识
def my_lf_len(s):
    sun = 0
    for _ in s:
        sun += 1
    print(sun)


s1 = 'hello word'
my_lf_len(s1)
l1 = [1, 2, 3, 3, 5, 56, 6, 6]
my_lf_len(l1)


# 1，函数是什么？
# 功能体，一个函数封装的一个功能
# 结构：
'''
def 函数名():
    函数体
'''


# 2，函数什么时候执行
# 被调用的时候执行 函数名+（）
def my_lf_len(s):
    sum = 0
    for _ in s:
        sum += 1
    print(sum)


my_lf_len('how are you?')


# 3，函数的返回值 return
def tantan():
    print('搜索')
    print('左滑动一下')
    print('右滑动一下')
    # return
    print('发现美女，打招呼')
    # return '美女一枚'
    # return ['恐龙一堆']
    # return '小萝莉', '肯德基', '御姐'
    return {'name': 'alnk', 'age': 18}, [1, 2, 3, 4, 5]    # 这算多个值


ret = tantan()
print(ret, type(ret))
# 调用一次执行一次
tantan()
tantan()
tantan()

# 返回值
'''
return: 
    1，终止函数
    2，给函数的调用者（执行者）返回值
        return             --->  None 
        return   单个值    --->  单个值   --被返回的数据是什么数据类型就是什么类型
        return   多个值    ---> (多个值,) --元组
'''
