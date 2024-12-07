from flask import Flask
from .settings.dev import DevelopementConfig
from .settings.prop import ProductionConfig
from flask_wtf import CSRFProtect
from flask_session import Session
from flask_sqlalchemy import SQLAlchemy

config = {
    "dev": DevelopementConfig,
    "prop": ProductionConfig,
}

db = SQLAlchemy()

"""日志安装初始化函数"""
import logging

import logging
from logging.handlers import RotatingFileHandler

# 把日志相关的配置封装成一个日志初始化函数
def setup_log(Config):
    # 设置日志的记录等级
    logging.basicConfig(level=Config.LOG_LEVEL)  # 调试debug级
    # 创建日志记录器，指明日志保存的路径、每个日志文件的最大大小、保存的日志文件个数上限
    file_log_handler = RotatingFileHandler(Config.LOG_FILE, maxBytes=Config.LOG_MAX_BYTE, backupCount=Config.LOG_COUNT)
    # 创建日志记录的格式 日志等级 输入日志信息的文件名 行数 日志信息
    formatter = logging.Formatter('%(levelname)s %(filename)s:%(lineno)d %(message)s')
    # 为刚创建的日志记录器设置日志记录格式
    file_log_handler.setFormatter(formatter)
    # 为全局的日志工具对象（flaskapp使用的）添加日志记录器
    logging.getLogger().addHandler(file_log_handler)

"""APP的初始化函数"""
def init_app(config_name):

    app = Flask(__name__)

    # 设置配置类
    global Config
    Config = config.get(config_name)

    # 加载配置
    app.config.from_object(Config)

    # 开启CSRF防范功能
    CSRFProtect(app)

    # 开启session功能
    Session(app)

    # 数据库初始化
    db.init_app(app)

    # 日志安装
    setup_log(Config)

    # 首页模块
    from .apps.index import index_blu
    app.register_blueprint(index_blu,url_prefix='')

    return app