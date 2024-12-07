from . import Config
class ProductionConfig(Config):
    """生产模式下的配置"""
    # 调试模式
    DEBUG = False
    # 日志等级
    LOG_LEVEL = "INFO"
    REDIS_HOST = '127.0.0.1'
    SQLALCHEMY_DATABASE_URI = "mysql://root:mysql@127.0.0.1:3306/students?charset=utf8"