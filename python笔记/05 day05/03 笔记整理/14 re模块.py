#!/usr/bin/env python3
# author:Alnk(李成果)
import re


# 1 findall() 匹配所有
ret = re.findall("\d+", 'h2b3123')
print(ret, type(ret))  # ['2', '3123'] <class 'list'>
print("------------ 1 --------------------")

# 分组遇到findall，优先显示分组中匹配到的内容
# ( ) 分组匹配
ret = re.findall('www.(baidu|oldboy).com', 'www.oldboy.com')
print(ret)  # ['oldboy']

# 如何取消分组优先？  ?:
ret = re.findall('www.(?:baidu|oldboy).com', 'www.oldboy.com')
print(ret)  # ['www.oldboy.com']
print("------------ 2 --------------------")


# 2 search() 只匹配从左到右的第一个
ret = re.search('\d+','h2b3123')
print(ret)  # <_sre.SRE_Match object; span=(1, 2), match='2'>
print(ret.group())  # 2
print("------------ 3 --------------------")

ret = re.search('\d+','aaaab123a1')
if ret:
    print(ret.group())  # 123
print("------------ 4 --------------------")


# 3 compile() # 节省时间
# compile 节省时间 一条正则表达式用多次
# '\d+'  --> 正则规则 --> python代码 --> 将字符串按照代码执行匹配
ret = re.compile('\d+')  # 先写好正则表达式
r = ret.findall('ahkfgilWIVKJBDKvjgheo')  # 匹配所有
if r:
    print(r)
print("------------ 5 --------------------")

r = ret.search('ahkfgilsk0194750dfjWIVKJBDKvjgheo')  # 只匹配从左到右的第一个
if r:
    print(r.group())  # 0194750
print("------------ 6 --------------------")


# 4 finditer 节省空间 结果的条数很多的时候
ret = re.finditer('\d+','dskh1040dsvk034fj048d3g5h4j')
for r in ret:
    print(r.group())
print("------------ 7 --------------------")


# 练习题
# 匹配标签
s = '<h1>abc</h1>'
ret = re.search('<(\w+)>', s)
print(ret.group())
print("------------ 8 --------------------")

# 分组
s = '<h1>abc</h1>'
ret = re.search('<(\w+)>(.*?)<(/\w+)>', s)
print(ret.group())   # <h1>abc</h1>
print(ret.group(1))  # h1
print(ret.group(2))  # abc
print(ret.group(3))  # /h1
print("------------ 9 --------------------")

# 分组标签
s = '<h1>abc</h1>'
ret = re.search('<(?P<tag>\w+)>(.*?)<(/\w+)>', s)
print(ret.group('tag'))  # h1
print("------------ 10 --------------------")

s = '<h1>abc</h1>'
ret = re.search('<(?P<tag1>\w+)>(.*?)</(?P=tag1)>', s)
print(ret)  # <_sre.SRE_Match object; span=(0, 12), match='<h1>abc</h1>'>
print(ret.group())  # <h1>abc</h1>
print(ret.group('tag1'))  # h1
print("------------ 11 --------------------")

# 还可以在分组中利用?<name>的形式给分组起名字
# 获取的匹配结果可以直接用group('名字')拿到对应的值
ret = re.search("<(?P<tag_name>\w+)>\w+</(?P=tag_name)>", "<h1>hello</h1>")
print(ret.group('tag_name'))  # 结果 ：h1
print(ret.group())  # 结果 ：<h1>hello</h1>
print("------------ 12 --------------------")

# 如果不给组起名字，也可以用\序号来找到对应的组，表示要找的内容和前面的组内容一致
# 获取的匹配结果可以直接用group(序号)拿到对应的值
ret = re.search(r"<(\w+)>\w+</\1>","<h1>hello</h1>")
print(ret.group(1))  # h1
print(ret.group())  # 结果 ：<h1>hello</h1>
