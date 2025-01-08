#!/usr/bin/env python3
# author: Alnk(李成果)
import pymysql


# 需求
# 获取所有女生的信息[id,name,sex,age]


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
sql = "select id, name, sex, age from student where sex = 2 "


# 4.执行sql语句
count = cursor.execute(sql)


# 5.格式化输出
print("总计: %s" % count)
for line in cursor.fetchall():
    print(line)


# 6.结束关闭
cursor.close()
conn.close()
