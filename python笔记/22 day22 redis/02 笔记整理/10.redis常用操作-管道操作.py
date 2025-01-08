#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
"""
# @Author: Alnk(李成果)
# @Email: 1029612787@qq.com
# @Date: 2021/4/27 4:02 下午
"""
# python对redis管道操作
# redis默认在执行每次请求都会创建（连接池申请链接）和断开（归还连接池）一次连接操作，
# 如果想要再一次请求中指定多个命令，则可以使用pipline实现一次请求指定多个命令，
# 并且默认情况下一次pipline是原子性操作
import redis


# 创建连接池
pool = redis.ConnectionPool(
    host="192.168.3.104",
    port=6380,
    decode_responses=True,
)

# 创建链接对象
r = redis.StrictRedis(connection_pool=pool)

# 管道操作
pipe = r.pipeline()

pipe.set("p1", "python")
pipe.set("p2", "js")
pipe.set("p3", "go")

pipe.execute()  # 上面的set要么全部执行成功，要么一个都不执行
