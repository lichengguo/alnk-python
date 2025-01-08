#!/usr/bin/env python3
# author: Alnk(李成果)

# python中一切数据皆为对象
# 我们使用的所有数据都是具体类的实例对象，比如str，list等等


# 可以实例化出无数个对象 可以点击去看源码，就是一个类
s1 = "hello"
s2 = str("world")
print(s1, s2)

l1 = list([1, 2, 3])
l2 = list([3, 4, 5])
print(l1, l2)

# 特殊的，只能实例化出2个对象
b1 = bool(1)
b2 = bool(0)
print(b1)
print(b2)
