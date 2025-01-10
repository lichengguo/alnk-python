#!/usr/bin/env python3
# author:Alnk(李成果)


# 1. 三次重试机会
# 2. 每次输入错误时显示剩余错误次数
name = "alnk"
password = "123"
code = "abcd"
count = 3  # 可输错次数

while count > 0:
    your_name = input("请输入账号：").strip()
    your_password = input("请输入密码：").strip()
    your_code = input("请输入验证码：").lower().strip() # 验证码不区分大小写

    # 判断验证码、账号、密码是否正确
    if your_code != code or your_name != name or your_password != password:
        count = count - 1
        print("验证码或账号或密码有误，请重新输入")
        print("剩余次数为[%s]" % count)
        continue
    else:
        print("登陆成功")
        break
# 循环正常结束会执行下面的else
else:
    print("系统锁定, 联系管理员")