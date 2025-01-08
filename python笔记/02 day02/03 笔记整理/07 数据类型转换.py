#!/usr/bin/env python3
# author:Alnk(李成果)

"""
bool <---> int
str  <--->  int
    s1 = '100'  全部由数字组成的str ---> int
    int(s1)
    str(100)
str  <--->  bool  非空即True   '' 空即False

"""

print("-------- bool <---> int ------------ ")
print(int(True))  # 1
print(int(False))  # 0
print(bool(1))  # True 非零为True
print(bool(-1))  # True
print(bool(0))  # False


print("-------- str  <--->  int ------------ ")
print(int("100"))  # 100
# print(int("a"))  # 会报错
print(str(100))  # 100


print("-------- str  <--->  bool ------------ ")
print(bool("a"))  # True 非空为true
print(bool(""))  # False
