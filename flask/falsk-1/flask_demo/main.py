from flask import Flask
# 新增一个配置文件,在配置文件中设置配置信息
from config import Config
from flask import request
# from collections import OrderedDict  # 有序字典

app = Flask(__name__)

# 调用app.config加载配置
app.config.from_object(Config)


from werkzeug.routing import BaseConverter

class RegexConverter(BaseConverter):
    def __init__(self,url_map,*args):
        super(RegexConverter, self).__init__(url_map)
        # 正则参数
        self.regex = args[0]

# converter["路由转换器名称"] = 实现路由转换功能的自定义类
app.url_map.converters['re'] = RegexConverter
# 绑定路由
@app.route("/")
def index():
    return "hello flask"


# 默认情况下,路由使用的就是关键字参数,也叫"命名路由"
# router(路由地址, http请求方式 )
@app.route("/list/<int:page>/<string:content>",methods=["GET","POST"])
def mylist(content,page):
    return "第%s页<br>内容:%s" % (page,content)

# 正则匹配路由
@app.route("/login/<re('1\d{10}'):mobile>")
def login(mobile):
    return mobile

"""获取客户端的请求"""
@app.route("/request")
def req1():
    """获取查询字符串"""
    query_string = request.args
    # print(query_string)
    """打印效果: ImmutableMultiDict([('username', 'xiaoming'), ('user_id', '1')])"""

    # 获取一个参数的一个值
    username = request.args.get("username")
    # print(username)
    """打印效果: xiaoming"""

    # 获取一个参数的多个值
    # http://www.luffycity.cn:5000/request?username=xiaoming&user_id=1&love=吹牛&love=睡觉
    love = request.args.getlist("love")
    # print(love)
    """打印效果: ['吹牛', '睡觉']"""


    # 把传递过来的数据抓换成原生的字典
    data = request.args.to_dict()
    # print(data)
    """打印效果: {'username': 'xiaoming', 'user_id': '1', 'love': '吹牛'} """

    return "ok"

@app.route("/request2",methods=["POST"])
def req2():
    """获取post数据和请求头"""
    """针对request里面无法获取到的数据,则可以通过request.data来获取"""
    # print( request.data )
    # """打印结果:
    # b'{\n\t"username":"xiaoming",\n\t"age":18,\n\t"sex":1\n}'
    # """
    #
    # import json
    # from flask import json
    # data = json.loads(request.data)
    # print(data)
    # """打印结果:
    # {'username': 'xiaoming', 'age': 18, 'sex': 1}
    #
    # """
    #
    # """获取请求行数据"""
    # print( request.headers )
    # print( request.headers.to_list() )


    # """获取上传文件"""
    # print( request.files )
    # print( request.files.get("avatar") )
    # """打印效果:
    # ImmutableMultiDict([('avatar', <FileStorage: 'avatar.png' ('image/png')>)])
    # <FileStorage: 'avatar.png' ('image/png')>
    # """

    """通过request.json可以直接获取json数据"""
    print( request.json )
    """打印结果: 
    {'username': 'xiaoming', 'age': 18, 'sex': 1}
    """

    return "ok"



@app.route("/response")
def resp():
    """响应数据内容"""
    # 默认情况下,我们直接在视图中通过return就可以返回数据,只要是flask通过调用视图里面的钩子在return 帮我们进行相应处理,返回html也是的代码
    # return "<h1>ok</h1>"
    # return '<img src="http://flask.pocoo.org/static/logo.png">'

    # 相应json数据
    from flask import jsonify

    data = {
        "name":"xiaoming",
        "age":32,
        "son":{
            "name":"xiaobai",
            "age":9
        }
    }

    return jsonify(data)


from flask import redirect,url_for
@app.route("/response2")
def resp2():
    """页面跳转响应"""

    # 跳转到站外地址,例如京东
    # return redirect("http://www.jd.com")

    # 跳转到站内地址,例如其他页面
    # return redirect("/response3")
    # 跳转到站内视图函数对应的页面中[没有附带地址参数]
    # return redirect(url_for("index"))

    # 跳转到站内视图函数对应的页面中[有附带地址参数,通过命名参数传递路由参数]
    return redirect(url_for("login",mobile=13112341234))

@app.route("/response3")
def resp3():
    """在数据相应时,对相应状态码进行自定义"""
    return "创建成功!", 201

"""会话控制: cookie 和 session

在flask中会话控制的保存主要通过request和response来完成
session本质上就是保存在服务端中的一个文件,文件中存储了用户的会话信息[我们开发者设置进行的用户登录状态或者访问历史]
session依赖于cookie来实现,因为用户在每次请求服务端时,需要客户端发送属于当前用户的session文件名,一般这个文件名在客户端中使用cookie来保存的,名称一般是session_id

from flask import reuqest        # 请求对象 获取cookie信息
from flask import make_response  # 响应对象 设置cookie信息
"""
from flask import make_response
@app.route("/cookie/set_cookie")
def set_cookie():
    """保存cookie"""

    # return "python"
    response = make_response("python")  # 这一句代码和上面一句代码是一样
    response.set_cookie("uid","100",max_age=30,path="/cookie")
    return response

@app.route("/demo/get_cookie")
def get_cookie():

    # 获取cookie
    print( request.cookies )

    uid = request.cookies.get("uid","cookie失效了")

    return uid


@app.route("/cookie/get_cookie")
def get_cookie2():

    # 获取cookie
    print( request.cookies )

    uid = request.cookies.get("uid","cookie失效了")

    return uid

from flask import session
@app.route("/set_session")
def set_session():
    """设置session"""

    session["user_name"] = "小灰灰"

    return "ok"

@app.route("/get_session")
def get_session():
    """获取session"""

    uname = session.get("user_name","session数据没有了")

    return uname

if __name__ == '__main__':
    app.run()