#!/usr/bin/env python3
# author:Alnk(李成果)
# for 循环

s1 = 'python中国'
count = 0
while count < len(s1):
    print(s1[count])
    count += 1
print("-------------- 分隔符 -------------------")

# for 变量 in iterable:
#     pass
for i in s1:
    print(i, type(i))

print("-------------- 分隔符 -------------------")

for i in s1:
    print(i + 'nb')
