#!/usr/bin/env python3
# author:Alnk(李成果)

"""
列表的不足
    1 列表的数据量越大，查询速度越慢
    2 列表存储的数据没有什么关联性

基础数据类型 字典dict
    dic = {'name': 'tom'}
    字典是以键值对的形式存储的

数据类型的划分：
    可变的（不可哈希）数据类型：list dict set
    不可变（可哈希）的数据类型：tuple str int bool

字典的键key：必须是不可变得数据类型：int str
字典的值：任意数据类型 变量，对象
字典可以存储大量的数据，而且字典的查询速度非常快
字典的key 唯一的不重复的

字典 3.5之前是无序的
字典在3.5之后是有序的 初始化时的顺序

构建数据类型：大量的关系型数据时，要想到字典
"""

# 增：
# 有则修改，无则增加
print("------------------- 增 --------------------------")
dic = {'name': 'tom', 'age': 18, 'sex': 'boy'}
dic['high'] = 175
print(dic)  # {'name': 'tom', 'age': 18, 'sex': 'boy', 'high': 175}
dic['name'] = '日天'
print(dic)  # {'name': '日天', 'age': 18, 'sex': 'boy', 'high': 175}

# 有则不变，无则增加
dic.setdefault('weight',200)
print(dic)  # {'name': '日天', 'age': 18, 'sex': 'boy', 'high': 175, 'weight': 200}
dic.setdefault('age',73)
print(dic)  # {'name': '日天', 'age': 18, 'sex': 'boy', 'high': 175, 'weight': 200}


# 删除
# pop 按照key删除键值对,有返回值
print("------------------- 删 --------------------------")
dic = {'name': 'tom', 'age': 18, 'sex': 'boy'}
ret = dic.pop('name')
print(ret)  # tom
print(dic)  # {'age': 18, 'sex': 'boy'}

# clear 清空字典
dic.clear()
print(dic)  # {}

# del 删除整个字典或者某个键值对
dic = {'name': 'tom', 'age': 18, 'sex': 'boy'}
del dic
# print(dic)

dic = {'name': 'tom', 'age': 18, 'sex': 'boy'}
del dic['name']


# 改
print("------------------- 改 --------------------------")
dic = {'name': 'tom', 'age': 18, 'sex': 'boy'}
dic['name'] = '日天'
print(dic)  # {'name': '日天', 'age': 18, 'sex': 'boy'}

dic = {"name":"jin","age":18,"sex":"male"}
dic2 = {"name":"tom","weight":75}
dic2.update(dic)   # 将dic的键值对覆盖添加到dic2中，dic不变。
print(dic2)  # {'name': 'jin', 'weight': 75, 'age': 18, 'sex': 'male'}
print(dic)  # {'name': 'jin', 'age': 18, 'sex': 'male'}


# 查
print("------------------- 查 --------------------------")
dic = {'name': 'tom', 'age': 18, 'sex': 'boy'}
print(dic['name'])  # tom
# print(dic['name1'])  # 报错
ret = dic.get('name')
print(ret)  # tom
ret = dic.get('name1')
print(ret)  # None
ret = dic.get('name1', '没有此键')
print(ret)  # 没有此键

for i in dic:
    print(i,dic[i])

# 其他方法：
# dic.keys() dic.values() dic.items()
print(dic.keys(),type(dic.keys()))  # dict_keys(['name', 'age', 'sex']) <class 'dict_keys'>

for key in dic.keys():
    print(key,type(key))

print("------------------------- 1 -------------------")

for v in dic.values():
    print(v)

print("------------------------ 2 --------------------")
print(list(dic.items()))  # [('name', 'tom'), ('age', 18), ('sex', 'boy')]


# 分别赋值
print("-------------------- 分别赋值 -------------------------")
a, b = 1, 4
print(a,b)  # 1 4

a, b = (1,4)
print(a, b, type(a))  # 1 4 <class 'int'>

a, b = [[1,2,3],'tom']
print(a,b)  # [1, 2, 3] tom


# 嵌套
print("-------------------- 嵌套 -------------------------")
dic = {
    'name_list': ['张三', '李四', 'TOM'],
    1:{'name':'TOM', 'age': 18},
    'TOM': {}
}
# 1，给列表追加一个值：'王五'
# dic['name_list'].append('王五')
# print(dic)  # {'name_list': ['张三', '李四', 'TOM', '王五'], 1: {'name': 'TOM', 'age': 18}, 'TOM': {}}

# 2，将 列表中的TOM 变成小写
# print(dic['name_list'][-1].lower())  # tom
# dic['name_list'][-1] = dic['name_list'][-1].lower()
# print(dic)  # {'name_list': ['张三', '李四', 'tom'], 1: {'name': 'TOM', 'age': 18}, 'TOM': {}}

# 3，给{'name':'TOM', 'age': 18} 增加一个键值对 sex: 男。
print(dic[1])
dic[1]['sex'] = '男'
print(dic)  # {'name_list': ['张三', '李四', 'TOM'], 1: {'name': 'TOM', 'age': 18, 'sex': '男'}, 'TOM': {}}
