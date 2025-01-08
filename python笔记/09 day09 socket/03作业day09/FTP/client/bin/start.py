#!/usr/bin/env python3
# author:Alnk(李成果)
import os
import sys


sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from client.core.main import FTPClient


if __name__ == '__main__':
    name = input('请输入账号>>>:')
    pwd = input('请输入密码>>>:')
    fc = FTPClient(name, pwd)
    fc.run()
