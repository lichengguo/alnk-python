#!/usr/bin/env python3
# author:Alnk(李成果)
# 字符串常用操作方法
# 对字符串进行的任何操作都会形成一个新字符串，与原字符串无关


# 索引
print("-------------- 字符串索引 --------------")
s1 = 'python中国'
s2 = s1[0]
print(s2, type(s2))
s3 = s1[2]
print(s3)
print(s1[-1])


# 切片：顾首不顾尾
print("-------------- 字符串切片 --------------")
s4 = s1[0:6]
print(s4)
s8 = s1[:6]
print(s8)
s5 = s1[2:6]
print(s5)
s6 = s1[:]
print(s6)

# 切片+步长 [起始索引: 结尾索引: 步长]
s7 = s1[:5:2]
print(s7)

# 反着取值（反向步长）
print(s1[-1:-4:-1])
print(s1[-3::1])
print(s1[-3::-1])


# upper lower
# upper 全大写
# lower 全小写
print("----------------- upper 和 lower ------------------")
s1 = 'aLNk'
s2 = s1.lower()
print(s2)
print(s1)
s3 = s1.upper()
print(s3)

# 例子
# username = input('请输入用户名>>>:')
# password = input('请输入密码>>>:')
# code = 'afREd'.upper()
# your_code = input('请输入验证码>>>:').upper()
# if code == your_code:
#     if username == 'tom' and password == '123':
#         print('登录成功')
# else:
#     print('验证码错误')


# strip
# 默认(指定)去除字符串两边的换行符，制表符，空格。
# lstrip  rstrip
print("----------------- strip ------------------")
s1 = ' \talnk\n'
print(s1)
print(s1.strip())

s2 = 'reaeareelexqw'
print(s2.strip('qwer'))  # aeareelex

s3 = '   alnk   '
print(s3.lstrip())
print(s3.rstrip())

# 例子
# username = input('请输入用户名').strip()
# password = input('请输入密码').strip()
# if username == 'tom' and password == '123':
#     print('登录成功')


# find index
# find  通过元素找索引，找到第一个则返回，找不到返回-1
# index 通过元素找索引，找到第一个则返回，找不到则报错
print("---------------- find 和 index -----------------")
s1 = '深圳南山pythonon中国'
i = s1.find('w')
print(i)  # -1
i = s1.find('中')
print(i)  # 12
# i = s1.index('w')  # 会报错
# print(i)
i = s1.index('p')
print(i)  # 4


# startswith endswith
# startswith 判断以...为开始
# endswith 判断以...为结尾
print("---------------- startswith 和 endswith -----------------")
s1 = '中国ChinaChina'
print(s1.startswith("中"))  # True
print(s1.startswith("C", 2, 7))  # True
print(s1.startswith("bb", 2, 5))  # False
print(s1.endswith("ba", 2, 5))  # False
print(s1.endswith('na'))  # True


# split
# split 默认(可指定分隔符)以空格为分割，返回一个列表。
# str ----> list
print("---------------- split -----------------")
s1 = 'alnk tom 深圳 广东'
s11 = ':alnk:tom:深圳:广东'
s12 = 'alnk:tom:深圳:广东'
l1 = s1.split()
print(l1)  # ['alnk', 'tom', '深圳', '广东']

l2 = s11.split(':')
print(l2)  # ['', 'alnk', 'tom', '深圳', '广东']

# 指定分隔次数
l3 = s12.split(':', 1)
print(l3)  # ['alnk', 'tom:深圳:广东']


# join
# join 可以操作任何数据类型（由多个对象组成即可），并不止字符串
print("---------------- join -----------------")
s1 = 'alnk'
s2 = '_'.join(s1)
print(s2)
s2 = '*'.join(s1)
print(s2)

# 列表拼接
# 前提条件：此列表必须全部是有字符串元素组成
l1 = ['alnk', 'tom', '深圳', '广东']
s2 = ' '.join(l1)
print(s2)
s3 = '*'.join(l1)
print(s3)


# replace
# replace  默认全部替换 也可以设置替换次数
print("---------------- replace -----------------")
s1 = 'python深圳 深圳是一个很美丽的城市，我爱深圳'
s2 = s1.replace('深圳', '北京')
print(s2)
s2 = s1.replace('深圳', '北京', 1)
print(s2)


# count
# count  计算某个元素出现的次数
print("---------------- count -----------------")
s1 = 'barryafdfdafdaaa'
i = s1.count('a')
print(i)


# is 系列
print("---------------- is 系列 -----------------")
name = 'alnk123'
print(name.isalnum())  # 字符串由字母或数字组成 True
print(name.isalpha())  # 字符串只由字母组成 False
print(name.isdigit())  # 字符串只由数字组成 False


# len 内置函数,统计字符串长度
print("---------------- len -----------------")
s1 = 'fjdsklfsjafldsfjskladfjsladfjldksa'
print(len(s1))
