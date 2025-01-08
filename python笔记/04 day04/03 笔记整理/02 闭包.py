#!/usr/bin/env python3
# author:Alnk(李成果)

# 什么是闭包
# 1，闭包存在于函数中
# 2，闭包就是内层函数对外层函数（非全局变量）的引用
# 3，最内层函数名会被逐层的返回，直至返回给最外层


# 不是闭包,name 是全局变量
# name = 1
# def func():
#     print(name)


# 这才是闭包
def func():
    name = 'tom'
    def inner():
        print(name)
    return inner

ret = func()
print(ret.__closure__)  # (<cell ...>,) 如果返回cell，就证明是一个闭包。返回None 就不是闭包
print(ret.__closure__[0].cell_contents)
print("------------- 1 --------------------")


# 这也是闭包
def func(name):
    # name = 'tom'    # name参数 相当于这行代码
    def inner():
        print(name)
    return inner

n1 = 'tom'
ret = func(n1)
print(ret.__closure__)
print("------------- 2 --------------------")


# 闭包的作用
# 解释器遇到闭包，会触发一个机制，这个闭包不会随着函数的结束而释放
# 1，不是闭包的情况，函数里面定义的变量会随着函数的结束而释放
def func(step):
    num = 1
    num += step
    print(num)
for i in range(5):
    func(2)
print("------------- 3 --------------------")
# 3 3 3 3 3

# 2，闭包情况下：不会随着函数的结束而释放
def func(step):
    num = 1
    def inner():
        nonlocal num
        num += step
        print(num)
    return inner
f = func(2)
for i in range(5):
    f()
print("------------- 4 --------------------")
# 3 5 7 9 11


# 闭包举例 爬虫
from urllib.request import urlopen
import ssl


def but():
    ssl._create_default_https_context = ssl._create_unverified_context  # 取消ssl证书验证
    context = urlopen("https://www.cnblogs.com/lichengguo/p/14649122.html").read()
    def get_content():
        return context
    return get_content

fn = but()
content = fn()  # 获取内容
print(content.decode('utf-8'))  # 中文显示

## 中间又执行了很多步程序，然后再次调用爬虫爬取的内容
## 不需要再次请求URL了，直接从变量中获取内容即可
content2 = fn()
print(content2.decode('utf-8'))
