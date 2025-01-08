#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
"""
# @Author: Alnk(李成果)
# @Email: 1029612787@qq.com
# @Date: 2021/4/27 10:50 上午
"""
import redis


# 创建连接池
pool = redis.ConnectionPool(
    host="192.168.3.104",
    port=6380,
    decode_responses=True,
)


# Redis连接连接池
# 创建链接对象
r = redis.Redis(connection_pool=pool)

# 设置集合
r.sadd("set1", "v1", "v2", "v3")

# 显示集合
print(r.smembers("set1"))  # {'v2', 'v3', 'v1'}

# 设置集合
r.sadd("set1", "v2")

# 显示集合
print(r.smembers("set1"))  # {'v2', 'v3', 'v1'}
print("----------- 1 ----------------------------")


# strictRedis连接连接池
rs = redis.StrictRedis(connection_pool=pool)

# 设置列表
rs.lpush("list2", "python", "go", "js")

# 获取列表全部数据
print(rs.lrange("list2", 0, -1))  # ['js', 'go', 'python']
print("----------- 2 ----------------------")
