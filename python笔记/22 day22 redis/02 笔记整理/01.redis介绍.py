#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
"""
# @Author: Alnk(李成果)
# @Email: 1029612787@qq.com
# @Date: 2021/4/27 9:54 上午
"""
# 1. redis简介
# redis是一个 key-value 存储系统
# 它支持存储的value类型很多
# 包括string(字符串)、list(列表)、set(集合)、zset(sorted set --有序集合)和hash（哈希类型）
# 这些数据类型都支持 push/pop、add/remove 及 取交集、并集、差集等更丰富的操作，而且这些操作都是原子性的
# 在此基础上，redis支持各种不同方式的排序，为了保证效率，数据都是缓存在内存中
# redis会周期性的把更新的数据写入磁盘或者把修改操作写入追加的记录文件，并且在此基础上实现了 master-slave(主从)同步

# 1.1 使用Redis有哪些好处？
# 速度快，因为数据存在内存中，类似于HashMap，HashMap的优势就是查找和操作的时间复杂度都是O(1)
# 支持丰富数据类型，支持string，list，set，sorted set，hash
# 支持事务，操作都是原子性，所谓的原子性就是对数据的更改要么全部执行，要么全部不执行
# 丰富的特性：可用于缓存，消息，按key设置过期时间，过期后将会自动删除

# 1.2 redis相比memcached有哪些优势？
# memcached所有的值均是简单的字符串，redis作为其替代者，支持更为丰富的数据类型
# redis的速度比memcached快很多
# redis可以持久化其数据

# 1.3 redis常见性能问题和解决方案？
# Master最好不要做任何持久化工作，如RDB内存快照和AOF日志文件
# 如果数据比较重要，某个Slave开启AOF备份数据，策略设置为每秒同步一次
# 为了主从复制的速度和连接的稳定性，Master和Slave最好在同一个局域网内
# 尽量避免在压力很大的主库上增加从库
# 主从复制不要用图状结构，用单向链表结构更为稳定，即：Master <- Slave1 <- Slave2 <- Slave3...
# 这样的结构方便解决单点故障问题，实现Slave对Master的替换。如果Master挂了，可以立刻启用Slave1做Master，其他不变

# 1.4 MySQL里有2000w数据，redis中只存20w的数据，如何保证redis中的数据都是热点数据？
# 相关知识：redis 内存数据集大小上升到一定大小的时候，就会施行数据淘汰策略。
# redis 提供 6种数据淘汰策略
# voltile-lru：从已设置过期时间的数据集（server.db[i].expires）中挑选最近最少使用的数据淘汰
# volatile-ttl：从已设置过期时间的数据集（server.db[i].expires）中挑选将要过期的数据淘汰
# volatile-random：从已设置过期时间的数据集（server.db[i].expires）中任意选择数据淘汰
# allkeys-lru：从数据集（server.db[i].dict）中挑选最近最少使用的数据淘汰
# allkeys-random：从数据集（server.db[i].dict）中任意选择数据淘汰
# no-enviction（驱逐）：禁止驱逐数据

# 1.5 Memcache与Redis的区别都有哪些？
# 1.5.1 存储方式
# Memecache把数据全部存在内存之中，断电后会挂掉，数据不能超过内存大小
# Redis有部份存在硬盘上，这样能保证数据的持久性
# 1.5.2 数据支持类型
# Memcache对数据类型支持相对简单
# Redis有复杂的数据类型
# 1.5.3 value大小
# redis最大可以达到1GB，而memcache只有1MB

# 1.6 Redis 常见的性能问题都有哪些？如何解决？
# 1.6.1 Master写内存快照
# save命令调度rdbSave函数，会阻塞主线程的工作，当快照比较大时对性能影响是非常大的，会间断性暂停服务，所以Master最好不要写内存快照
# 1.6.2 Master AOF持久化
# 如果不重写AOF文件，这个持久化方式对性能的影响是最小的
# 但是AOF文件会不断增大，AOF文件过大会影响Master重启的恢复速度
# Master最好不要做任何持久化工作，包括内存快照和AOF日志文件，特别是不要启用内存快照做持久化
# 如果数据比较关键，某个Slave开启AOF备份数据，策略为每秒同步一次
# 1.6.3 Master调用BGREWRITEAOF重写AOF文件
# AOF在重写的时候会占大量的CPU和内存资源，导致服务load过高，出现短暂服务暂停现象
# 1.6.4 Redis主从复制的性能问题
# 为了主从复制的速度和连接的稳定性，Slave和Master最好在同一个局域网内

# 1.7 redis 最适合的场景
# Redis最适合所有数据in-memory的场景，虽然Redis也提供持久化功能，但实际更多的是一个disk-backed的功能，跟传统意义上的持久化有比较大的差别
# 1.7.1 会话缓存（Session Cache）
# 最常用的一种使用Redis的情景是会话缓存（session cache）
# 用Redis缓存会话比其他存储（如Memcached）的优势在于：Redis提供持久化
# 当维护一个不是严格要求一致性的缓存时，如果用户的购物车信息全部丢失，大部分人都会不高兴的，
# 幸运的是，随着 Redis 这些年的改进，很容易找到怎么恰当的使用Redis来缓存会话的文档
# 1.7.2 全页缓存（FPC）
# 除基本的会话token之外，Redis还提供很简便的FPC平台。
# 回到一致性问题，即使重启了Redis实例，因为有磁盘的持久化，用户也不会看到页面加载速度的下降，这是一个极大改进，类似PHP本地FPC。
# 1.7.3 队列
# Redis在内存存储引擎领域的一大优点是提供 list 和 set 操作，这使得Redis能作为一个很好的消息队列平台来使用
# Redis作为队列使用的操作，就类似于本地程序语言（如Python）对 list 的 push/pop 操作
# 1.7.4 排行榜/计数器
# Redis在内存中对数字进行递增或递减的操作实现的非常好。集合（Set）和有序集合（Sorted Set）也使得我们在执行这些操作的时候变的非常简单
# Redis只是正好提供了这两种数据结构。所以，我们要从排序集合中获取到排名最靠前的10个用户–我们称之为“user_scores”，
# 我们只需要像下面一样执行即可：
# 当然，这是假定你是根据你用户的分数做递增的排序。如果你想返回用户及用户的分数，你需要这样执行
# ZRANGE user_scores 0 10 WITHSCORES
# 1.7.5 发布/订阅
# 最后（但肯定不是最不重要的）是Redis的发布/订阅功能。
# 发布/订阅的使用场景确实非常多。
# 我已看见人们在社交网络连接中使用，还可作为基于发布/订阅的脚本触发器，甚至用Redis的发布/订阅功能来建立聊天系统
