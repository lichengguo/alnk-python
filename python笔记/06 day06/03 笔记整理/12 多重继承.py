#!/usr/bin/env python3
# author: Alnk(李成果)
# 多重继承


class Animal:
    def __init__(self, name):
        self.name = name

    def run(self):
        print('running')

    def sleep(self):
        print('sleeping')


class Fly:
    def fly(self):
        print('芜湖起飞...')


class Bat(Animal, Fly):     # 多重继承
    pass


class Ying(Animal, Fly):    # 多重继承
    pass


y = Ying('鹰')
y.run()
y.fly()
