#!/usr/bin/env python3
# author:Alnk(李成果)


# 利用if语句写出猜大小的游戏
# 设定一个理想数字
# 比如：66，让用户输入数字，如果比66大，则显示猜测的结果大了
# 如果比66小，则显示猜测的结果小了
# 只有等于66，显示猜测结果正
num = 66
flag = True
while flag:
    user_num = input("请输入数字(退出Q): ")
    if user_num.lower().strip() == "q":
        break
    if user_num.isdigit():
        user_num = int(user_num)
        if user_num > num:
            print("结果大了")
        elif user_num < num:
            print("结果小了")
        else:
            print("结果正确")
            flag = False
    else:
        print("您输入的不是数字哦")


# 提示用户输入麻花藤. 判断用户输入的对不对. 如果对, 提示真聪明, 如果不对, 提示 你是xx么
user_str = input("请输入麻花藤：")
if user_str.strip() == '麻花藤':
    print("真聪明")
else:
    print("你是xx么")


# 使用while循环输入 1 2 3 4 5 6 8 9 10
count = 0
while count < 10:
    count += 1
    if count == 7:
        continue
    print(count)


# 输出1-100内的所有奇数
count = 1
while count < 100:
    if count % 2 == 1:
        print(count)
    count = count + 1


# 输出 1-100 内的所有偶数
count = 1
flag = True
while flag:
    if count == 100:
        flag = False
    if count % 2 != 1:
        print(count) 
    count = count + 1


# 求1-2+3-4+5 ... 99的所有数的和
"""
odd_sum = 0     # 奇数总和
even_sum = 0    # 偶数总和
count = 1
flag = True

while flag:
    if count == 99:
        flag = False

    if count % 2 == 1:
        odd_sum = odd_sum + count
    else:
        even_sum = even_sum + count

    count = count + 1

sum = odd_sum - even_sum
print("和为:",sum)
"""

# 另外一种解法
sum = 0
count = 1
while count < 100:
    # 能除尽为偶数，否则为奇数
    if count % 2 == 0:
        sum = sum - count
    else:
        sum = sum + count
    count += 1
print(sum)