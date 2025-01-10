#!/usr/bin/env python3
# author: Alnk(李成果)
import subprocess
# subprocess 目的是提供统一的模块来实现对系统命令或脚本的调用
# python3没有了commands模块，subprocess模块就是为了替换commands模块、os.system这些模块
# subprocess模块可以调用操作系统命令，python在linux可以执行shell命令，
# subprocess每执行一条命令，会开启一个子进程（即shell）来执行命令，相当于每执行一条命令，打开一个独立程序窗口，这个就是进程

# subprocess模块 三种执行命令的方法
# subprocess.run(*popenargs, input=None, timeout=None, check=False, **kwargs) 官方推荐
# subprocess.call(*popenargs, timeout=None, **kwargs) 跟上面实现的内容差不多，另一种写法
# subprocess.Popen() 上面各种方法的底层封装


# 1 subprocess.run
# run方法 返回一个对象，执行一条命令返回一个对象，通过对象拿到命令结果
# 1.1 正确的命令
s = subprocess.run(
    ["df", "-h"],
    # PIPE是一个管道，管道相当于建立一个进程执行命令，命令结果通过管道返回python的标准输出，
    # 如果命令执行错误了，管道返回到标准错误
    stderr=subprocess.PIPE,     # stderr是标准错误，输出错误信息
    stdout=subprocess.PIPE,     # stdout是标准输出，输出正确信息
)

print(s.returncode)  # 0 返回命令返回状态
print(s.args)        # ['df', '-h'] 返回命令参数
print("---------------- 0 --------------")

print(s)
print(type(s))  # <class 'subprocess.CompletedProcess'>
print("---------------- 1 --------------")

print(s.stdout)
print(type(s.stdout))  # <class 'bytes'>
print("---------------- 2 --------------")

print(s.stdout.decode())
print(type(s.stdout.decode()))  # <class 'str'>
print("---------------- 3 --------------")

# 1.2 错误的命令或者参数
s2 = subprocess.run(
    ["df", "-123456"],  # 错误的参数命令
    stderr=subprocess.PIPE,
    stdout=subprocess.PIPE,

    # 这里如果没有注释掉，如果命令返回的状态非0，那么会导致程序报错
    # check=True,
)

print(s2.stdout.decode())
print(type(s2.stdout.decode()))  # <class 'str'>
print("---------------- 4 --------------")

print(s2.stderr.decode())
print(type(s2.stderr.decode()))  # <class 'str'>
# df: illegal option -- 1
# usage: df [-b | -H | -h | -k | -m | -g | -P] [-ailn] [-T type] [-t] [filesystem ...]
print("---------------- 5 --------------")

# 1.3 复杂的命令或者参数
s3 = subprocess.run(
    ["ls", "-l", "|", "grep", "client.py"],
    stderr=subprocess.PIPE,
    stdout=subprocess.PIPE,
)

# 报错
print(s3.stderr.decode())
print("---------------- 6 --------------")
# ls: grep: No such file or directory
# ls: |: No such file or directory

s4 = subprocess.run(
    # ["ls", "-l", "|", "grep", "client.py"],
    "ls -l | grep client.py",
    stderr=subprocess.PIPE,
    stdout=subprocess.PIPE,
    shell=True,  # 不需要帮忙拼接参数，直接交给系统去执行shell命令
)
print(s4.stdout.decode())  # -rw-r--r--  1 lichengguo  staff   854 Mar 25 09:55 client.py
print(s4.stderr.decode())
print("---------------- 7 --------------")


# 2 subprocess.call()
# call() 执行命令，返回命令执行状态 ， 0 or 非0
s2 = subprocess.call(["ls", "-la"])
print("---------------- 8 --------------")
print(s2)  # 0
print("---------------- 9 --------------")


# 3 subproces.spopen() 方法
# subprocess.Popen(): 用于执行 shell 命令，结果返回三个对象，分别是标准输入，标准输出，标准错误输出
# 常用参数
# args: shell命令，可以是字符串或者序列类型（如：list，元组）
# stdin, stdout, stderr: 分别表示程序的标准输入、输出、标准错误
# preexec_fn: 只在Unix平台下有效，用于指定一个可执行对象（callable object），它将在子进程运行之前被调用，执行命令之前可以调一个python函数
# cwd: 用于设置子进程的当前目录
# env: 用于指定子进程的环境变量。如果env = None，子进程的环境变量将从父进程中继承。 设置环境变量
# shell=True的意思是这条命令不需要帮忙拼接参数，直接交给系统去执行shell命令

# Popen调用后会返回一个对象，可以通过这个对象拿到命令执行结果或状态等，该对象有以下方法

s3 = subprocess.Popen(
    "ls -l",
    # "ls -123456",
    shell=True,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,

    # 这里如果没有注释掉，如果命令返回的状态非0，那么会导致程序报错
    # check=True,
)
print(s3)  # <subprocess.Popen object at 0x7fee6f334160>
print("---------------- 10 --------------")
print(s3.stdout)  # <_io.BufferedReader name=3>
print(s3.stdout.read().decode())
print("---------------- 11 --------------")
# 输出结果
# total 48
# -rw-r--r--  1 lichengguo  staff   202 Apr 23 17:18 base.py
# -rw-r--r--  1 lichengguo  staff   854 Mar 25 09:55 client.py
# -rw-r--r--  1 lichengguo  staff  1155 Mar 25 09:55 server.py
# -rw-r--r--  1 lichengguo  staff   493 Apr 23 16:47 struct模块.py
# -rw-r--r--  1 lichengguo  staff  4653 Apr 25 10:25 subprocess模块.py
print(s3.stdout.read().decode())  # 没有输出结果，只能read一次
print("---------------- 12 --------------")

# print(s3.stderr.read().decode())
# ls: illegal option -- 2
# usage: ls [-@ABCFGHLOPRSTUWabcdefghiklmnopqrstuwx1%] [file ...]

