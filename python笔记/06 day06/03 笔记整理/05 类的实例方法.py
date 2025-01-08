#!/usr/bin/env python3
# author:Alnk(李成果)
# 类的实例方法


class Hero:
    def __init__(self, name, sex, hp, exp, ce):
        self.name = name
        self.sex = sex
        self.hp = hp
        self.exp = exp
        self.ce = ce

    def attack(self, dog):  # 类的实例方法，简称方法
        print('%s 攻击了 %s' % (self.name, dog))


tom = Hero('tom', 'male', 100, 70, 60, )  # 类的实例化
tom.attack('小黑')  # 调用方法

jerry = Hero('jerry', 'male', 100, 70, 20, )
jerry.attack('大黄')
