from flask import Flask
# 新增一个配置文件,在配置文件中设置配置信息
from config import Config
from flask import request

app = Flask(__name__)
app.config.from_object(Config)



"""请求上下文"""
class Model(object):
    def __init__(self):
        print("模型接受到数据,num=%s" % request.args.get("username") )

@app.route("/context")
def context():
    Model()
    return "ok"

@app.route("/context2")
def context2():
    Model()
    return "ok"

"""应用上下文"""
from flask import current_app
@app.route('/context3')
def context3():

    # current_app 只是app对象在视图被请求时的一个代理对象[别名对象]
    print( current_app.username ) # 我们可以直接调用app对象所拥有的属性和方法
    return "应用上下文"




from flask import g
class Model2(object):
    def __init__(self):
        print("模型接受到数据,num=%s" % g.username )



@app.route('/context4')
def context4():
    # g是一个临时的全局对象,只会在本次请求中获取到数据
    g.username = request.args.get("username")
    Model2()
    return "应用上下文"

if __name__ == '__main__':
    # app 系统应用对象
    app.username='应用上下文的username'
    print('----运行项目之前----')
    app.run()