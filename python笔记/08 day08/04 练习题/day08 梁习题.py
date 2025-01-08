#!/usr/bin/env python3
# author:Alnk(李成果)
# 1、new方法和init方法执行的执行顺序
# 先执行 __new__ 方法，后执行 __init__ 方法


# 2、call方法在什么时候被调用
#


# 3、请用写一个类，用反射为这个类添加一个静态属性
class A(object):
    pass


def foo():
    print("in foo...")


setattr(A, "foo", foo)
A.foo()  # in foo...
print("-------------- 1 ----------------------------")


# 4、请用反射为上题的类的对象添加一个属性name,值为你的名字
setattr(A, "name", "Alnk")
print(A.name)  # Alnk
print("-------------- 2 ----------------------------")


# 5、请使用new方法实现一个单例模式
class Config(object):
    """配置文件类"""
    user = "root"
    pwd = "root123"
    db_name = "mysql"
    ip = "192.168.1.2"
    port = 3306
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super().__new__(cls)
        return cls._instance


cf1 = Config()
print(id(cf1))  # 140441860078896
cf2 = Config()
print(id(cf2))  # 140441860078896
cf1.user = "admin"
print(cf1.user, cf2.user)  # admin admin
print("-------------- 3 ----------------------------")


# 6、校验两个文件的一致性
import hashlib


def get_md5(path: str):
    """
    获取文件的md5
    @param path: 文件路径
    @return: 文件md5串
    """
    md5 = hashlib.md5()

    with open(path) as f:
        for i in f.readline():
            print("+++", i)
            md5.update(i.encode("utf-8"))
    return md5.hexdigest()


a = get_md5("a.txt")
b = get_md5("b.txt")
print(a == b)
print("-------------- 4 ----------------------------")


# 7、加密的密文登陆
import getpass


def login():
    user_name = input("用户名>>>:")
    user_pwd = getpass.getpass("密码>>>:")  # 在终端好使，在pycharm不可以

    if user_name == "alnk" and user_pwd == "123":
        print("登录成功")
    else:
        print("登录失败")


# login()
print("-------------- 5 ----------------------------")


# 8、完成一个既可以向文件输出又可以向屏幕输出的日志设置
import logging.config


# 定义三种日志输出格式 开始
# 标准版
standard_format = '[%(asctime)s][%(threadName)s:%(thread)d][task_id:%(name)s][%(filename)s:%(lineno)d]' \
                  '[%(levelname)s][%(message)s]'  # 其中name为getlogger指定的名字

# 定义日志输出格式 结束
logfile_name = r'staff.log'  # log文件名

# log配置字典
LOGGING_DIC = {
    'version': 1,  # 版本
    'disable_existing_loggers': False,  # 可否重复使用之前的logger对象
    'formatters': {
        'standard': {
            'format': standard_format
        },
    },
    'filters': {},
    'handlers': {
        # 打印到终端的日志
        'stream': {
            'level': 'DEBUG',
            'class': 'logging.StreamHandler',  # 打印到屏幕
            'formatter': 'standard'
        },
        # 打印到文件的日志,收集info及以上的日志  文件句柄
        'file': {
            'level': 'INFO',
            'class': 'logging.handlers.RotatingFileHandler',  # 保存到文件
            'formatter': 'standard',   # 标准
            'filename': logfile_name,  # 日志文件
            'maxBytes': 30000,         # 日志大小 30000 bit
            'backupCount': 5,          # 轮转文件数
            'encoding': 'utf-8',       # 日志文件的编码，再也不用担心中文log乱码了
        },
    },
    'loggers': {
        # logging.getLogger(__name__)拿到的logger配置
        '': {
            'handlers': ['stream', 'file'],  # 这里把上面定义的两个handler都加上，即log数据既写入文件又打印到屏幕
            'level': 'DEBUG',                # 总级别
            'propagate': True,               # 向上（更高level的logger）传递
        },
    },
}


def load_my_logging_cfg():
    logging.config.dictConfig(LOGGING_DIC)  # 导入上面定义的logging配置
    logger = logging.getLogger(__name__)    # 生成一个log实例
    logger.info('It works!')                # 记录该文件的运行状态


load_my_logging_cfg()
