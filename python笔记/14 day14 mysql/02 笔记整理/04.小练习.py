#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
"""
# @Author: Alnk(李成果)
# @Email: 1029612787@qq.com
# @Date: 2021/4/26 5:06 下午
"""
import pymysql


# 删除一条数据


# 1.创建连接
conn = pymysql.connect(
    host='192.168.3.121',
    port=3306,
    user='root',
    password='root123',
    db='student',
    charset='utf8mb4'
)


# 2.创建游标
cursor = conn.cursor()


# 3.编写sql语句
sql = "delete from student where name = 'tom';"


# 4.执行sql语句
tag = cursor.execute(sql)


# 5.提交
conn.commit()


print(tag)  # 影响的行数 1


# 6.结束关闭
cursor.close()
conn.close()
