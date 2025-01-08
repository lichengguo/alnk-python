from flask import Flask

from config import Config

app = Flask(__name__)
app.config.from_object(Config)

"""使用flask_script启动项目"""
from flask_script import Manager
manage = Manager(app)

"""自定义flask_script终端命令"""
from flask_script import Command
class HelloCommand(Command):
    """命令的相关描述"""
    def run(self):
        with open("text.txt","w") as f:
            f.write("hello\r\nhello")
            pass

        print("这是执行了hello命令")

manage.add_command('hello', HelloCommand() )

@app.route("/")
def index():
    return "index"

if __name__ == '__main__':
    manage.run()