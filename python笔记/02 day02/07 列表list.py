#!/usr/bin/env python3
# author:Alnk(李成果)
# 列表 list
# 容器类的数据类型：基础数据类型之一 list
# 列表可以存储大量的数据，列表是有序的
# 列表有索引，切片，切片（步长）


# 索引，切片
print("------------- 列表的索引和切片 --------------------")
l1 = [100, 'tom', True, [1, 2, 3]]
print(l1[0], type(l1[0]))  # 100 <class 'int'>
print(l1[-2])  # True
# 顾首不顾尾
print(l1[:3])  # [100, 'tom', True]


# 增删改查其他操作
print("------------- 列表增删改查 --------------------")


# 增
print("------------- 增 --------------------")
l1 = ['tom', 'jerry', '深圳', '广东', '南山']
# append 追加
l1.append("666")
print(l1)  # ['tom', 'jerry', '深圳', '广东', '南山', '666']

# insert插入
l1.insert(1,'lilei')
print(l1)  # ['tom', 'lilei', 'jerry', '深圳', '广东', '南山', '666']
# extend 迭代着追加，增加多个（拆解成最小的元素追加到列表最后）
l1.extend('abc')
print(l1)  # ['tom', 'lilei', 'jerry', '深圳', '广东', '南山', '666', 'a', 'b', 'c']
l1.extend([1,2,3])
print(l1)  # ['tom', 'lilei', 'jerry', '深圳', '广东', '南山', '666', 'a', 'b', 'c', 1, 2, 3]


# 删
print("------------- 删 --------------------")
l1 = [100, 'tom', True, [1, 2, 3]]

# pop 按照索引删除 有返回值，如果不加索引，默认删除最后一个元素
ret = l1.pop(-1)
print(ret)  # [1, 2, 3]

# remove  按照元素删除
l1.remove('tom')
print(l1)  # [100, True]

# clear清空列表
l1.clear()
print(l1)  # []

# del从内存中删除整个列表，或者按照索引删除单个元素，多个元素
l1 = [100, 'tom', True, [1, 2, 3]]
del l1[0]  # 按照索引删除
del l1[:2] # 按照切片删除
del l1
# print(l1)  # 会报错


# 改
print("------------- 改 --------------------")
# 按照索引改值
l1 = [100, 'tom', True, [1, 2, 3]]
l1[1] = 'sb'
print(l1)  # [100, 'sb', True, [1, 2, 3]]
# 按照切片改值
l1[:3] = 'abcd'
print(l1)  # ['a', 'b', 'c', 'd', [1, 2, 3]]


# 查：可以索引切片 for循环
print("------------- 查 ------------------")
l1 = [100, 'tom', True, [1, 2, 3]]
for i in l1:
    print(i)


# 其他操作方法
print("------------- 其他操作方法 ------------------")
l1 = [100, 'tom', True, [1, 2, 3]]
print(len(l1))  # 元素个数 4
# count 次数
ret = l1.count('tom')
print(ret)  # 1


# index 通过元素找索引，找不到报错
print("------------- index ------------------")
l1 = [100, 'tom', 'a', True, [1, 2, 3]]
ret = l1.index('a')
print(ret)  # 2


# sort 排序
print("------------- sort ------------------")
l2 = [5, 6, 4, 0, 9, 1, 7, 8]
l2.sort()  # 从小到大
print(l2)  # [0, 1, 4, 5, 6, 7, 8, 9]
l2.sort(reverse=True)  # 从大到小
print(l2)  # [9, 8, 7, 6, 5, 4, 1, 0]
l2.reverse()  # 翻转
print(l2)


# 列表的嵌套
print("---------------- 列表的嵌套 ----------------")
l1 = [1, 2, 'jerry', [1, 'tom', 3, ]]
# 1, 将l1中的'jerry'变成大写并放回原处
# 2，给小列表[1,'tom',3,]追加一个元素,'中国'
# 3，将列表中的'tom'通过字符串拼接的方式在列表中变成'tomsb'
# 1
l1[2] = l1[2].upper()
print(l1)  # [1, 2, 'TAIBAI', [1, 'alex', 3]]
# 2
l1[3].append("中国")
print(l1)  # [1, 2, 'JERRY', [1, 'tom', 3, '中国']]
# 3
# l1[3][1] = l1[3][1] + "sb"
# print(l1)  # [1, 2, 'JERRY', [1, 'tomsb', 3, '中国']]
# 3
l1[3][1] = "tomsb"
print(l1)


# range 可以视为一个可控的数字范围的列表，多与for循环结合
print("------------------ range ----------------")
for i in range(1,10):  # [1,2,3,4,...9]
    print(i)

for i in range(20):  # [0,1,2,3,4,...19]
    print(i)

for i in range(1,10,2):  # [1,2,3,4,...9]
    print(i)

print(range(10))


# 倒着取值 顾首不顾尾
print("--------------------------------")
for i in range(10, 1, -1):
    print(i)

# range 打印列表的索引
print("--------------------------------")
l1 = ['tom', 'jerry', '中国','广东', '深圳']
for index in range(len(l1)):
    print(index)

print("--------------------------------")
for i in l1:
    print(i)
