#!/usr/bin/env python3
# author: Alnk(李成果)
import pymysql


# 插入一条数据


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
sql = "insert into student (name,sex,class,age) value ('tom','2','405','38')"


# 4.执行sql语句
cursor.execute(sql)


# 5.提交
conn.commit()


# 6.结束关闭
cursor.close()
conn.close()
