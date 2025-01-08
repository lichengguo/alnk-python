#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
"""
# @Author: Alnk(李成果)
# @Email: 1029612787@qq.com
# @Date: 2021/4/27 2:38 下午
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


# lpush(name,values)：在列表中添加元素，每个新元素都从左边开始添加
r.lpush("list_1", 1, 2)

# lrange(name, start, end): 获取列表中的元素
print(r.lrange("list_1", 0, -1))  # ['2', '1']

r.lpush("list_1", "88")
print(r.lrange("list_1", 0, -1))  # ['88', '2', '1']
print("-------------- 1 --------------------------")

# lpushx(name,value)：在列表中添加元素，只有在name存在时才添加
r.lpushx("list_4", 1)
print(r.lrange("list_4", 0, -1))  # []

r.lpush("list_4", 2)
r.lpushx("list_4", 1)
print(r.lrange("list_4", 0, -1))  # ['1', '2']
print("-------------- 2 --------------------------")

# llen(name)：name对应的list元素的长度
print(r.llen("list_4"))
print("-------------- 3 --------------------------")

# linsert(name, where, refvalue, value) 在name对应的列表的某个值前或后插入一个新值，
# where指定前或后(before/after)，refvalue参考值即指定的元素，value要插入的值
r.lpush("list_5", 1, 2)
r.linsert("list_5", "after", 2, "python")
r.linsert("list_5", "before", 1, "redis")
print(r.lrange("list_5", 0, -1))  # ['2', 'python', 'redis', '1']
print("-------------- 4 --------------------------")

# lset(name,index,value): 对列表中的某个索引位的值修改
r.lpush("list_6", 1, 2, 3, "a", "b", "c")
print(r.lrange("list_6", 0, -1))    # ['c', 'b', 'a', '3', '2', '1']
r.lset("list_6", "3", "AA")
print(r.lrange("list_6", 0, -1))    # ['c', 'b', 'a', 'AA', '2', '1']
print("-------------- 5 --------------------------")

# lrem(name,count,value)：在name对应的list中删除指定的值
r.lpush("list_9", 1, 2, 3, "a", "b", "b", "c", 1,)
print(r.lrange("list_9", 0, -1))  # ['1', 'c', 'b', 'b', 'a', '3', '2', '1']
r.lrem("list_9", 1, "b")
print(r.lrange("list_9", 0, -1))  # ['1', 'c', 'b', 'a', '3', '2', '1']
print("-------------- 6 --------------------------")

# lpop(name)：在name对应的列表的左侧获取第一个元素并删除，并返回参数的元素
# lindex(name,index)：在name对应的列表中根据索引获取列表元素
# ltrim(name,start,end)：在name对应的列表中移除start到end之间的值
# lrange(name,start,end)：列表分片获取数据
# rpoplush(src,dst):获取源列表最后一个元素的值，并将它添加到目标列表中的最左边
# blpop(keys,timeout)：将多个列表排列，按照从左到右去pop对应列表的元素
# brpoplpush(src,dst,timeout=0)：从一个列表的右侧移除一个元素并将其添加到另一个列表的左侧
