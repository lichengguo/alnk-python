#!/usr/bin/env python3
# author:Alnk(李成果)

# 元组 tuple 基础数据类型之一
# 存储数据，重要的数据。

tu1 = (100, True, [1, 2, 3])
# 元组没有增删改，可以查询
for i in tu1:
    print(i)

# 元组也有索引切片
print(tu1[0])

# 元组里面的列表是可以更改的
tu1 = (100, True, [1, 2, 3])
tu1[-1].append(666)
print(tu1)

# 补充
# tuple
# 元组中如果只有一个元素且没有逗号（那他不是元组），则与该元素数据类型相同。
tu1 = (1)
tu2 = ('tome')
print(tu1, type(tu1))  # 1 <class 'int'>
print(tu2, type(tu2))  # tome <class 'str'>
