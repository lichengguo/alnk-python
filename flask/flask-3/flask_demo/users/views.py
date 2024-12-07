from . import user_blu
from flask import render_template
# 2. 给蓝图对象创建视图
@user_blu.route('/home')
def home():
    # return '<img src="/users/lib/alipay.png">'

    return render_template("index2.html")