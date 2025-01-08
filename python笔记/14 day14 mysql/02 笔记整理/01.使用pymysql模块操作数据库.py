#!/usr/bin/env python3
# author: Alnk(李成果)

# 需要安装 pymysql 模块
# pip install pymysql
import pymysql


# 1. 创建和数据库服务的链接
conn = pymysql.connect(
    host='192.168.3.121',
    port=3306,
    user='root',
    password='root123',
    charset='utf8mb4',
    db='student'
)


# 2. 创建游标对象
cursor = conn.cursor()


# 3. 中间可以使用游标完成对数据库的操作
sql = "select * from student;"


# 4. 执行sql语句函数，返回值是sql语句的影响行数
count = cursor.execute(sql)
print('被影响的行数', count)  # 被影响的行数 100
print("---------------- 1 ----------------------------")

print(cursor.fetchone())    # 获取一行数据，类型为元组
print("---------------- 2 ----------------------------")
# (1, '赵华', 1, 307, 22, '对于勤奋的人来说，成功不是偶然；对于懒惰的人来说，失败却是必然。', 1, None, None)


print(cursor.fetchmany(3))  # 获取多行数据
print("---------------- 3 ----------------------------")
# 注意，前面已经读取了一行，所以直接从第二行开始读
# (
# (2, '程星云', 1, 301, 20, '人生应该如蜡烛一样，从顶燃到底，一直都是光明的。', 1, None, None),
# (3, '陈峰', 1, 504, 21, '在不疯狂，我们就老了，没有记忆怎么祭奠呢？', 1, None, None),
# (4, '苏礼就', 1, 502, 20, '不要为旧的悲伤，浪费新的眼泪。', 1, None, None)
# )


# 5. 格式化输出本次操作的所有数据
# print(cursor.fetchall())    # 获取全部数据
for line in cursor.fetchall():
    print(line)


# 6. 关闭资源，先关闭游标，在关闭连接
cursor.close()
conn.close()

# 注意，如果是修改，插入数据，需要提交语句，只是查询则不需要
# conn.commit()
