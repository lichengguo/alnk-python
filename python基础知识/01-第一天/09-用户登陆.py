#!/usr/bin/env python3
# author:Alnk(李成果)


# 1. 三次重试机会
# 2. 每次输入错误时显示剩余错误次数
name = "alnk"
password = "123"
code = "abcd"
count = 3  # 可输错次数

while count > 0:
    your_name = input("请输入账号：")
    your_password = input("请输入密码：")
    your_code = input("请输入验证码：")

    # 判断验证码
    if your_code.lower().strip() != code:
        count = count - 1
        print("验证码有误，请重新输入")
        print("剩余次数为[%s]" % count)
        continue
    
    # 判断账号
    if your_name.strip() != name:
        count = count - 1
        print("账号有误，请重新输入")
        print("剩余次数为[%s]" % count)
        continue
    
    # 判断密码
    if your_password.strip() != password:
        count = count - 1
        print("密码有误，请重新输入")
        print("剩余次数为[%s]" % count)
        continue
    else:
        print("登陆成功")
        break

# 循环正常结束会执行下面的else
else:
    print("系统锁定, 联系管理员")