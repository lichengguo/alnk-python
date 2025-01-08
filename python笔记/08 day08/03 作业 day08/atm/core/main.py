#!/usr/bin/env python3
# author: Alnk(李成果)
from atm.core.admin import Admin
from atm.core.login import Login
from atm.core.user import User


def view():
    """
    视图函数
    """
    login = Login()
    ret = login.login()
    if ret:
        if ret['role'] == 'admin':
            a = Admin(ret['name'])
            a.run()
        elif ret['role'] == 'user':
            u = User(ret['name'])
            u.run()
        else:
            print("无效用户")
    else:
        print("登录失败，请重新登录")
