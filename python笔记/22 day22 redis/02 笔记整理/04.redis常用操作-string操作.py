#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
"""
# @Author: Alnk(李成果)
# @Email: 1029612787@qq.com
# @Date: 2021/4/27 10:59 上午
"""
# redis中的String在在内存中按照一个name对应一个value来存储的
# set key value [EX seconds] [PX milliseconds] [NX|XX]
# 参数
# EX 过期时间（秒）
# PX 过期时间（毫秒）
# NX 如果设置为True，则只有name不存在时，当前set操作才执行，保证redis数据安全
# XX 如果设置为True，则只有name存在时，当前set操作才执行


import redis


# 创建连接池
pool = redis.ConnectionPool(
    host="192.168.3.104",
    port=6380,
    decode_responses=True,
)

# 创建链接对象
r = redis.StrictRedis(connection_pool=pool)

# 设置值
r.set("test_k2", "test_v2", ex=3, nx=True)

# 获取值
print(r.get("test_k2"))  # test_v2
print("----------- 1 ---------------------")


# 常用操作
# setnx(name,value)：设置值，只有在name不存在是才执行操作
r.setnx("test_k3", "v3")

# setex(name, time, value)：设置值过期时间，单位为秒
r.setex("test_k4", 100, "v4")

# psetex(name,time_ms,value)：设置值，过期时间为毫秒
r.psetex("test_k5", 100000, "v5")

# mset(*args,**kwargs)：批量设置多个值
r.mset({"test_k6": "v6", "test_k7": "v7"})

# get(name)：获取值
print(r.get("test_k6"))
print(r.get("test_k7"))

# getrange(key,start,end)：获取子序列,根据字节获取
r.set("test_k8", "abcdefg")
print(r.getrange("test_k8", 1, 2))  # bc
r.set("test_k9", "a中国bc")
print(r.getrange("test_k9", 0, 3))  # a中 注意到2结束会报错，根据字节获取

# setrange(name,oofset,value)：修改字符串内容，从指定字符串索引开始向后替换（新值太长时，则向后添加）
r.setnx("test_k10", "abcdefghijklmn")
r.setrange("test_k10", 2, "中国")
print(r.get("test_k10"))  # ab中国ijklmn

# setbit(name,offset,value)：对name对应值的二进制表示的位进行操作
# getbit(name,offset)：获取name对应的二进制位表示的值，只能是0或1
r.set("test_k11", "p")
print(r.get("test_k11"))   # p
# 打印p,q对应的ascii码
print(ord("p"), ord("q"))  # 112 113
# 打印ascii码对应的二进制
print(bin(ord('p')), bin(ord('q')))  # 01110000 01110001
print('修改之前，第7位的值为: ', r.getbit('test_k11', '7'))  # 0
# 设置二进制位的第7位为1，相当于移动ascii码位112为113对应的字符为q
r.setbit('test_k11', '7', '1')
print('修改以后，第7位的值为: ', r.getbit('test_k11', '7'))  # 1
print(r.get('test_k11'))  # q
print("----------- 2 ---------------------")

# strlen(name)：返回name对应值的字节长度，一个汉字3个字节
r.setnx("test_k12", "中a")
print(r.strlen("test_k12"))  # 4

# incr(self,name,amount=1)：自增 name对应的值，当name不存在时，则创建name=1，否则自增
r.set("test_k13", "1")
r.incr("test_k13")
print(r.get("test_k13"))  # 2
r.incr("test_k13", "3")
print(r.get("test_k13"))  # 5

# decr(self,name,amount=1)：自减 name对应的值，当name不存在时，则创建name＝amount，否则，则自减
r.set("test_k14", "10")
r.decr("test_k14", "3")
print(r.get("test_k14"))  # 7
r.decr("test_k15")
print(r.get("test_k15"))  # -1

# append(key,value)：在name对应的值后面追加内容
r.set("test_k16", "10")
print(r.get("test_k16"))  # 10
r.append("test_k16", "111")
print(r.get("test_k16"))  # 10111
