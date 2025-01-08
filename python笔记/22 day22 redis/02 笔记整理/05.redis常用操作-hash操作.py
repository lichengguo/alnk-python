#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
"""
# @Author: Alnk(李成果)
# @Email: 1029612787@qq.com
# @Date: 2021/4/27 11:56 上午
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

# 设置值
# hset(name,key,value)：在name对应的hash中设置一个键值对，不存在则创建否则修改
r.hset("h_set", "python", "3.5")

# 获取值
# hget(name,key)：获取hash中的value
print(r.hget("h_set", "python"))  # 3.5

# 设置值
r.hset("h_set", "redis", "4.0")
# 获取值
print(r.hget("h_set", "redis"))  # 4.0

# 获取h_set所有值
# hgetall(name): 获取hash的所有键值对
print(r.hgetall("h_set"))  # {'python': '3.5', 'redis': '4.0'}
print("------------------- 1 -------------------------------")


# hmset(name,mapping)：在name对应的hash中批量设置键值对
r.hmset("hash_more", {"k1": "v1", "k2": "v2", "k3": "v3"})
print(r.hget("hash_more", "k1"))   # v1
print(r.hgetall("hash_more"))      # {'k1': 'v1', 'k2': 'v2', 'k3': 'v3'}
print("------------------- 2 -------------------------------")

# hmget(name,keys,*args)：获取多个hash的key的值
print(r.hmget("hash_more", "k1"))               # ['v1']
print(r.hmget("hash_more", "k1", "k2", "k3"))   # ['v1', 'v2', 'v3']
print("------------------- 3 -------------------------------")


# hlen(name)：获取hash中键值对的个数
print(r.hlen("hash_more"))   # 3
print("------------------- 4 -------------------------------")


# hkeys(name)：获取hash中所有keys的值
print(r.hkeys("hash_more"))   # ['k1', 'k2', 'k3']
print("------------------- 5 -------------------------------")


# hvals(name):获取hash中所有value的值
print(r.hvals("hash_more"))  # ['v1', 'v2', 'v3']
print("------------------- 6 -------------------------------")


# hexists(name,key)：检查hash中是否存在key
print(r.hexists("hash_more", "k1"))   # True
print(r.hexists("hash_more", "k5"))   # False
print("------------------- 7 -------------------------------")


# hdel(name,*key)：删除hash中的key
print(r.hexists("hash_more", "k1"))    # True
r.hdel("hash_more", "k1")
print(r.hexists("hash_more", "k1"))    # False
print("------------------- 8 -------------------------------")


# hincrby(name,key,amount=1)：自增hash中指定的key的值，不存在则创建key=amount
r.hmset("hash_t1", {"k1": "1", "k2": "2", "k3": 3})
print(r.hgetall("hash_t1"))        # {'k1': '1', 'k2': '2', 'k3': '3'}
r.hincrby("hash_t1", "k1", "2")
print(r.hgetall("hash_t1"))        # {'k1': '3', 'k2': '2', 'k3': '3'}
r.hincrby("hash_t1", "k4", "4")
print(r.hgetall("hash_t1"))        # {'k1': '3', 'k2': '2', 'k3': '3', 'k4': '4'}
print("------------------- 9 -------------------------------")


# hscan(name,cursor=0,match=None,count=None)：增量迭代获取hash中数据，cursor游标，match匹配key默认所有，count获取的个数。
r.hmset('hash_t3', {'k1': '1', 'k2': '2', 'k3': '3', 'k4': '4', 'k1aa': '1', 'k2ab': '2', 'k3ac': '3', 'k4ad': '4af'})

print(r.hgetall('hash_t3'))
# {'k2': '2', 'k3': '3', 'k4': '4', 'k1aa': '1', 'k2ab': '2', 'k3ac': '3', 'k4ad': '4af', 'k1': '1'}

print(r.hscan('hash_t3', cursor=2, match='k2*', count=2))  # (0, {'k2': '2', 'k2ab': '2'})
print(r.hscan('hash_t3', cursor=2, match='k2*'))           # (0, {'k2': '2', 'k2ab': '2'})

print(r.hscan('hash_t3', cursor=2, match='k*'))
# (0, {'k2': '2', 'k3': '3', 'k4': '4', 'k1aa': '1', 'k2ab': '2', 'k3ac': '3', 'k4ad': '4af', 'k1': '1'})

print(r.hscan('hash_t3'))
# (0, {'k2': '2', 'k3': '3', 'k4': '4', 'k1aa': '1', 'k2ab': '2', 'k3ac': '3', 'k4ad': '4af', 'k1': '1'})
print("------------------- 10 -------------------------------")


# hscan_iter(name,match=None,count=None)：利用yield封装hscan创建生成器，实现分批获取数据
r.hmset('hash_t4', {'k1': '1', 'k2': '2', 'k3': '3', 'k4': '4', 'k5': '5', 'k6': '6', 'k7': '7', 'k8': '8'})
n1 = r.hscan_iter("hash_t4")
print(next(n1))    # ('k1', '1')
print(next(n1))    # ('k2', '2')
print(next(n1))    # ('k3', '3')
print(next(n1))    # ('k4', '4')
