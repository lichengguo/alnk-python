#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
"""
# @Author: Alnk(李成果)
# @Email: 1029612787@qq.com
# @Date: 2021/4/27 3:50 下午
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

# delete(*name)：根据删除redis中的任意数据类型
# string
r.set("d1", "v1")
print(r.get("d1"))  # v1
r.delete("d1")
print(r.get("d1"))  # None
print("------- 1 -----------")

# hash
r.hset("h_set", "python", "3.5")
print(r.hget("h_set", "python"))  # 3.5
r.delete("h_set")
print(r.hget("h_set", "python"))  # None
print("------- 2 -----------")

# exists(name)：检测redis的name是否存在
print(r.exists("d1"))  # 0
r.set("d2", "v2")
print(r.exists("d2"))  # 1
print("------- 2 -----------")

# keys(pattern='*')：根据模型获取redis的name
r.mset({"d1": "v1", "d2": "v2", "d3": "v3", "k1": "vk1", "k2": "vk1", "k3": "vk1"})
print(r.keys(pattern="k*"))  # ['k2', 'k3', 'k1']
print(r.keys(pattern="d*"))  # ['d1', 'd3', 'd2']
print("------- 3 -----------")

# expire(name, time)：为某个redis的某个name设置超时时间
r.set("e1", "v1")
r.expire("e1", 10)

# rename(src, dst)：对redis的name重命名为
r.set("r1", "v1")
r.rename("r1", "rr1")

# move(name, db)：将redis的某个值移动到指定的db下


# randomkey()：随机获取一个redis的name（不删除）
print(r.randomkey())
print("------- 4 -----------")

# type(name)：获取name对应值的类型
r.set("t1", "v1")
print(r.type("t1"))  # string
r.set("t2", 1)
print(r.type("t2"))  # string

r.lpush("t3", 1, 2, 3, 4)
print(r.type("t3"))  # list

r.hset("h_set", "python", "3.5")
print(r.hgetall("h_set"))  # {'python': '3.5'}
print(r.type("h_set"))     # hash

# scan(cursor=0, match=None, count=None)：同字符串操作，用于增量迭代获取key

# scan_iter(match=None, count=None)：同字符串操作，用于增量迭代获取key
