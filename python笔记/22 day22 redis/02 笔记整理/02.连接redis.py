#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
"""
# @Author: Alnk(李成果)
# @Email: 1029612787@qq.com
# @Date: 2021/4/26 5:22 下午
"""
# 安装redis模块
# pip3 install redis
# redis模块提供两个类Redis和StrictRedis用于实现Redis的命令，官方推荐使用StrictRedis类，不推荐Redis类
# StrictRedis用于实现大部分官方的命令，并使用官方的语法和命令
# Redis是StrictRedis的子类，用于向后兼容旧版本的redis-py


# 导入redis模块
import redis


# 1 Redis
# 创建redis链接对象
r = redis.Redis(
    host="192.168.3.104",
    port=6380,
    decode_responses=True,  # 这个参数决定返回结果是否decode, 表示输出为字符串
)

# 存储键值对
r.set("test_k1", "test_v1")

# 获取值
print(r.get("test_k1"))  # test_v1
print("------------- 1 ------------------------")


# 2 StrictRedis
# 创建redis链接对象
red = redis.StrictRedis(
    host="192.168.3.104",
    port=6380,
    decode_responses=True,
)

# 存储键值对
red.lpush("list1", "mongodb", "redis", "mysql")

# 获取值
print(red.lrange("list1", 0, -1))  # ['mysql', 'redis', 'mongodb']
print(red.llen("list1"))           # 3


# 默认redis入库编码是utf-8，如果要修改的话，需要指明 charset 和 decode_responses=True
# test = redis.StrictRedis(
#     host='localhost',
#     port=6379,
#     db=0,
#     password=None,
#     socket_timeout=None,
#     connection_pool=None,
#     charset='utf-8',
#     errors='strict',
#     decode_responses=False,
#     unix_socket_path=None
# )
