#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
"""
# @Author: Alnk(李成果)
# @Email: 1029612787@qq.com
# @Date: 2021/4/27 3:35 下午
"""
import redis


# 创建连接池
pool = redis.ConnectionPool(
    host="192.168.3.104",
    port=6380,
    decode_responses=True,
)

# 创建链接对象
r = redis.StrictRedis(connection_pool=pool)


# sadd(name,values)：添加元素到集合
# scard(name)：获取集合中元素的个数
# sdiff(keys,*args)：在第一个集合中的元素且不在其他集合的元素的集合
r.sadd('s1', 1, 2, 3)
r.sadd('s2', 4, 5, 2)
r.sadd('s3', 7, 8, 1)
print(r.sdiff('s1', 's2', 's3'))  # {'3'}
print("---------- 1 --------------------------------")


# sdiffstore(dest,keys,*args)：在第一个keys中的集合元素且不在其他集合中的元素添加到dest新集合中
r.sdiffstore('s4', 's1', 's2', 's3')
print(r.smembers('s4'))  # {'3'}
print("---------- 2 --------------------------------")


# sinter(keys,*args)：获取多个集合的并集
r.sadd('s1', 1, 2, 3)
r.sadd('s2', 4, 5, 2)
print(r.sinter('s1', 's2'))  # {'2'}
print("---------- 3 --------------------------------")


# sinterstore(dest, keys, *args)：获取多个集合的并集并将结果加入到dest集合中
r.sadd('sex1', 1, 2, 3, 4)
r.sadd('sex2', 4, 5, 2, 7)
r.sadd('sex3', 7, 8, 1, 4, 2)
r.sinterstore('sex4', 'sex1', 'sex2', 'sex3')
print(r.smembers('sex4'))  # {'2', '4'}
print("---------- 4 --------------------------------")


# sismember(name,value)：检查value是否在集合中
r.sadd('sex3', 7, 8, 1, 4, 2)
print(r.sismember('sex3', '8'))  # True
print(r.sismember('sex3', '9'))  # False
print("---------- 5 --------------------------------")


# smembers(name)：获取集合的所有成员

# smove(src,dst,value)：将源集合中的某个成员移动到目标集合中

# spop(name)：从集合的右侧（尾部）移除一个成员，并将其返回

# srandmember(name,numbers)：从name对应的集合中随机获取 numbers 个元素

# srem(name,values)：在name对应的集合中删除某些值

# sunion(keys,*args)：并集显示多个集合元素

# sunionstore(dest,keys,*args)：获取多一个name对应的集合的并集，并将结果保存到dest对应的集合中

# sscan(name,cursor=0,match=None,count=None)：同字符串的操作，用于增量迭代分批获取元素，避免内存消耗太大

# sscan_iter(name,match=None,count=None)：同字符串的操作，用于增量迭代分批获取元素，避免内存消耗太大
