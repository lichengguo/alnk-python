#!/usr/bin/env python3
# author: Alnk(李成果)
import struct  # 打包


# pack 打包
s1 = struct.pack('i', 1000)  # int 类型，打包后的大小为4个字节
print(s1)        # b'\xe8\x03\x00\x00'
print(type(s1))  # <class 'bytes'>
print("----------------------- 1 ------------------------")


# unpack 解包
temp = struct.pack('i', 200)

d1 = struct.unpack('i', temp)
print(d1)        # (200,) 解包出来的数据是一个元组
print(d1[0])     # 200
