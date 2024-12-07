from flask import Flask
from config import Config
from flask import render_template

app = Flask(__name__,template_folder='templates')
app.config.from_object(Config)

from flask import session
@app.route("/set_session")
def set_session():
    session["username"] = 'request数据'
    return "ok"



from flask import g
@app.route("/")
def index():
    title = "网页标题"
    dict1 = {"id":1,"username":"xiaoming","money":20.5}
    love  = ['睡觉','吹牛','敲代码']
    g.list1 = ['睡觉','吹牛','敲代码']
    g.book_list = [
        {"id":1,"name":"浪潮之巅","price":88.5},
        {"id":12,"name":"数学之美","price":68.5},
        {"id":12,"name":"数学之美","price":68.5},
        {"id":12,"name":"数学之美","price":68.5},
        {"id":13,"name":"硅谷之谜","price":108.533333},
        {"id":14,"name":"五年高考三年模拟","price":78.5},
    ]

    g.title2 = '<script>alert("大标题")</script>'
    g.question = '如果x=10,x<y,y>z,求z的取值范围?'

    return render_template("index.html",title=title,dict1=dict1,love=love)

"""自定义过滤器"""

def rev(data):
    data.reverse()
    return data

app.add_template_filter(rev,'myrev')

@app.route("/filter")
def myfilter():

    g.list1 = ['睡觉', '吹牛', '敲代码']

    return render_template("f.html")

if __name__ == '__main__':
    app.run()