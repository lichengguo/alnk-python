from flask import Blueprint
# 1. 创建蓝图对象
# user_blu = Blueprint('users', __name__)
# 访问静态文件的路径: users/lib/alipay.png
user_blu = Blueprint("users",__name__,static_folder='static_users',static_url_path='/lib',template_folder="templates_users")

# 3. 在当前文件中引入视图文件
from .views import *