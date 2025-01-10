from flask import Flask
# 新增一个配置文件,在配置文件中设置配置信息
from config import Config
from flask import request

app = Flask(__name__)
app.config.from_object(Config)

"""请求钩子"""
@app.before_first_request
def before_first():
    print("项目初始化以后第一次被访问!")

@app.before_request
def before_request():
    print("项目每一次被访问,视图执行之前,都会执行这个钩子!")

@app.after_request
def after_request(response):
    print("项目每一次被访问,视图执行之后,都会执行这个钩子!")
    return response

# 使用这个钩子,是在debug=Flase才有效果
@app.teardown_request
def teardown_request(exc):
    print("项目每一次被访问,视图执行以后,都会执行这个钩子! 一旦发生错误,会把错误对象传递到当前钩子")
    print( exc ) # 异常处理对象

class APIError(Exception):
    pass

"""抛出http异常和异常捕获"""

# 不仅可以不同的http请求错误
@app.errorhandler(404)
def errorhandler404(exc):
    """声明的异常处理函数, 必须设置一个位置参数来接收异常处理对象"""
    return '<h1 style="text-align: center;margin-top: 200px;">服务器搬家了</h1>'

# 还可以针对指定的异常类型进行捕获
@app.errorhandler(APIError)
def errorhandlerapi(exc):

    return '<h1 style="text-align: center;margin-top: 200px;">API挂了!</h1>'

from flask import abort
@app.route("/")
def index():
    # 主动抛出http相关的异常
    # abort(400)
    raise APIError("api相关的异常!")
    print("--------视图执行了!-----------")
    return ["1",2,{"name":'222'}]


if __name__ == '__main__':
    app.username='应用上下文的username'
    print('----运行项目之前----')
    app.run()