#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
"""
# @Author: Alnk(李成果)
# @Email: 1029612787@qq.com
# @Date: 2021/4/27 3:44 下午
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


# 在集合的基础上，为每个元素排序，元素的排序需要根据另外一个值来进行比较，
# 所以，对于有序集合，每一个元素有两个值，即：值和分数，分数专门用来做排序

# zadd(name,*args,**kwargs)：在name对应的有序集合中添加元素

# zcard(name)：获取name对应的有序集合元素的数量

# zcount(name,min,max)：获取name对应的有序集合中分数 在 [min,max] 之间的个数

# zincrby(name,value,amount)：自增name对应的有序集合的 name 对应的分数

# r.zrange(name, start, end, desc=False, withscores=Flase, score_cast_func=float)：按照索引范围获取name对应的有序集合的元素

# zrank(name, value)：获取某个值在 name对应的有序集合中的排行（从 0 开始）

# zrangebylex(name, min, max, start=None, num=None)：当有序集合的所有成员都具有相同的分值时，有序集合的元素会根据成员的 值

# zrem(name, values)：删除name对应的有序集合中值是values的成员

# zremrangebyrank(name, min, max)： 根据排行范围删除

# zremrangebyscore(name, min, max)：根据分数范围删除

# zremrangebylex(name, min, max)：根据值返回删除

# zscore(name, values)：获取name对应有序集合中 value 对应的分数

# zinterstore(dest, keys, aggregate=None)：获取两个有序集合的交集，如果遇到相同值不同分数，则按照aggregate进行操作

# zunionstore(dest, keys, aggregate=None)：获取两个有序集合的并集，如果遇到相同值不同分数，则按照aggregate进行操作

# zscan(name, cursor=0, match=None, count=None, score_cast_func=float)：同字符串相似，相较于字符串新增score_cast_func，用来对分数进行操作

# zscan_iter(name, match=None, count=None,score_cast_func=float)：同字符串相似，相较于字符串新增score_cast_func，用来对分数进行操作





