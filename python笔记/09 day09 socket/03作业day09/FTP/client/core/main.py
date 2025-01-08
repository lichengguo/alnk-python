#!/usr/bin/env python3
# author:Alnk(李成果)
import socket
import struct
import json
import hashlib
import os
import sys
import re
from client.conf.settings import IP, PORT, db_path


class FTPClient(object):
    def __init__(self, name, pwd):
        self.name = name
        self.pwd = pwd
        self.sock = socket.socket()
        self.__connect_server()

    def __connect_server(self):
        """连接服务器"""
        self.sock.connect((IP, PORT))

    def info_send_to_server(self, msg):
        """发送给服务端的报头信息"""
        bites_msg = json.dumps(msg).encode()
        bites_len = len(bites_msg)

        msg_pack = struct.pack('i', bites_len)
        last_msg = msg_pack + bites_msg
        self.sock.send(last_msg)

    def file_send_to_server(self, file_path, file_size, pointer=0):
        """传输文件到服务器"""
        # pointer 指针，默认为0
        already_size = 0  # 已经传递给服务器大小
        with open(file_path, 'rb') as f:
            f.seek(pointer)  # 调整指针位置
            # todo 如果一行文件非常大的话，这种读取方式可能有问题
            for line in f:
                self.sock.send(line)  # 循环发送数据到服务器
                already_size += len(line)
                self.view_bar(already_size, file_size - pointer)  # 进度条

    @staticmethod
    def size_and_md5(file):
        """统计文件字节数和md5"""
        md5 = hashlib.md5()
        size = 0
        with open(file, 'rb') as f:
            for line in f:
                size += len(line)
                md5.update(line)
        return size, md5.hexdigest()

    @staticmethod
    def get_md5(content):  # 密码md5
        md5 = hashlib.md5()
        md5.update(content.encode())
        return md5.hexdigest()

    @staticmethod
    def view_bar(already_size, total_size):
        """
        进度条
        @param already_size:
        @param total_size:
        @return:
        """
        num = int((already_size / total_size) * 100)
        r = '\r%s%s%%' % ('>' * num, num)
        sys.stdout.write(r)
        sys.stdout.flush

    def __recv_info_server(self):  # 接收来自服务端的报头信息
        data_length = self.sock.recv(4)
        info_length = struct.unpack('i', data_length)[0]  # 解包
        info_dict = json.loads(self.sock.recv(info_length))
        return info_dict

    def __recv_server_write_file(self, file_path, file_size, exist_size=0, mode='wb'):  # 接收数据，写入文件
        with open(file_path, mode) as f:
            recv_data = 0
            while recv_data < file_size - exist_size:
                data = self.sock.recv(1024)
                f.write(data)
                recv_data += len(data)
                self.view_bar(recv_data, file_size)

    def login(self):
        """登录"""
        pass_wd = self.get_md5(self.pwd)  # 密码进行md5加密
        msg = {'action': 'login', 'name': self.name, 'pwd': pass_wd}

        self.info_send_to_server(msg)         # 发送给服务端

        flag = self.sock.recv(1024).decode()  # 从服务端接收返回数据
        if flag == 'OK':
            return True
        else:
            return False

    def put(self):
        """
        上传文件
        @return:
        """
        print("上传文件提示命令: put filename")
        cmd = input("输入命令>>>:")
        # noinspection PyBroadException
        try:
            action, parameter = cmd.lstrip(" |\t").rstrip(" |\t").split(" ")
        except Exception:
            print("提示命令: put filename")
            return

        if action == 'put' and os.path.isfile(parameter):         # 判断输入的命令是否合法
            file_size, file_md5 = self.size_and_md5(parameter)    # 获取文件大小和md5
            file_name = os.path.basename(parameter)               # 获取命令参数中的文件名
            info = {
                'action': action,
                'file_name': file_name,
                'file_size': file_size,
                'file_md5': file_md5,
                'name': self.name,
            }

            self.info_send_to_server(info)        # 发送给服务端
            flag = self.sock.recv(1024).decode()  # 接收服务端返回的标志位
        else:
            print("提示命令: put filename")
            print("文件[%s]不存在" % parameter)
            return

        # 看服务器返回的标志位

        if flag == 'NO EXIST':
            # 待上传的文件在服务器上没有，全额传输
            self.file_send_to_server(parameter, file_size)
            end_flag = self.sock.recv(1024).decode()  # 接收服务端返回的标志位
            if end_flag == 'OK':
                print('\n文件上传完成,md5校验通过')
            else:
                print('\n文件上传有问题了')

        elif flag == 'NO':
            # 已经上传过了，不需要在上传了
            print('文件在服务器中已经存在了,不需要在上传了')

        elif flag == 'NO QUOTA':
            print("磁盘配额不够,请联系管理员修改磁盘配额")

        elif flag.isnumeric():
            # 待上传文件在服务器存在，断点续传
            print('该文件之前已经传输过一部分了，启用断点续传...')
            # pointer=int(flag)  直接接收服务器返回已存在的文件的大小
            self.file_send_to_server(parameter, file_size, pointer=int(flag))
            end_flag = self.sock.recv(1024).decode()  # 接收服务端返回的标志位
            if end_flag == 'OK':
                print('\n断点续传完成,md5校验通过')
            else:
                print('断点续传完成有问题了')

    def get(self):  # 下载
        cmd = input('输入命令>>>')
        try:
            action, parameter = cmd.replace(' ', '').split('|')
        except Exception:
            print('提示: put | filename')
            return False
        if action == 'get':  # 判断输入是否合法
            # 判断要下载的文件是否已经存在本地了
            file_name = parameter  # 获取文件名称
            file_path_name = os.path.join(db_path, self.name, file_name)  # db/self.name/file_name 目录下的文件
            if os.path.isfile(file_path_name):  # 不下载或者断点续传
                file_size, md5 = self.size_and_md5(file_path_name)  # 文件已经存在的大小
                info = {'action': action, 'file_name': file_name, 'name': self.name, 'pointer': file_size,
                        'file_md5': md5, }
                self.info_send_to_server(info)  # 发送给服务端的报头信息
                recv_info_dict = self.__recv_info_server()
                if recv_info_dict['stat'] == 'EXIST':  # 需要下载的文件和服务端的文件一致
                    print('文件已经完整的存在客户端了，不需要在下载了')
                elif recv_info_dict['stat'] == 'NO':  # 断点续传
                    print('该文件之前已经下载了一部分了，启用断点续传')
                    self.__recv_server_write_file(file_path_name, recv_info_dict['file_size'], mode='ab')  # 接收数据写入文件
                    if md5 == recv_info_dict['file_md5']:
                        print('\n断点续传完成，md5校验通过')
                    else:
                        print('\n断点续传md5校验未通过')
            else:  # 全额下载
                info = {'action': action, 'file_name': file_name, 'name': self.name, 'pointer': 0,
                        'file_md5': None}  # pointer 指针,文件已经存在的大小
                self.info_send_to_server(info)  # 发送给服务端的报头信息
                recv_info_dict = self.__recv_info_server()
                if recv_info_dict['stat'] == 'NO EXIST':  # 服务器不存在该文件
                    print('该文件在服务器上不存在')
                    return False
                recv_md5 = recv_info_dict['file_md5']  # 服务端传过来的md5
                recv_size = recv_info_dict['file_size']  # 服务端传过来的文件大小
                self.__recv_server_write_file(file_path_name, recv_size)  # 接收数据写入文件
                md5 = self.size_and_md5(file_path_name)[1]
                if md5 == recv_md5:
                    print('\n下载完成，md5校验通过')
                else:
                    print('\nmd5校验未通过')
        else:
            print('命令错误,提示: get | filename')
            return

    def ls(self):  # 显示
        cmd = input('输入命令>>>')
        try:
            action, parameter = cmd.replace(' ', '').split('|')
        except Exception:
            print('提示: ls | dirname1\dirname2\....')
            return False
        if action == 'ls':
            info = {'action': action, 'parameter': parameter, 'name': self.name}
            self.info_send_to_server(info)  # 发送给服务端
        else:
            print('提示: ls | dirname1\dirname2\....')
            return
        recv_data = self.sock.recv(1024)
        print(recv_data.decode())

    def mk(self):  # 新建
        cmd = input('输入命令>>>')
        try:
            action, parameter = cmd.replace(' ', '').split('|')
        except Exception:
            print('提示: mk | dirname1\dirname2\...')
            return False
        if action == 'mk' and not re.search(r'^\\|/', parameter):
            info = {'action': action, 'parameter': parameter, 'name': self.name}
            self.info_send_to_server(info)  # 发送给服务端
        else:
            print('提示: mk | dirname1\dirname2\...')
            return
        recv_data = self.sock.recv(1024)
        print(recv_data.decode())

    def rm(self):  # 删除
        cmd = input('输入命令>>>')
        try:
            action, parameter = cmd.replace(' ', '').split('|')
        except Exception:
            print('提示: rm | dirname1\dirname2\...')
            return False
        if action == 'rm':
            info = {'action': action, 'parameter': parameter, 'name': self.name}
            self.info_send_to_server(info)
        else:
            print('提示: rm | dirname1\dirname2\...')
            return
        data = self.sock.recv(1024)
        print(data.decode())

    def cd(self):  # 切换目录
        cmd = input('输入命令>>>')
        # noinspection PyBroadException
        try:
            action, parameter = cmd.replace(' ', '').split('|')
        except Exception:
            print("提示: cd | dirname1\\dirname2\\...")
            return False
        if action == 'cd':
            info = {'action': action, 'parameter': parameter, 'name': self.name}
            self.info_send_to_server(info)
        else:
            print("提示: cd | dirname1\\dirname2\\...")
            return False
        data = self.sock.recv(1024)
        print(data.decode())

    @staticmethod
    def logout():
        quit()

    def run(self):
        """入口函数、视图函数、反射函数"""
        option_list = [
            ("上传文件", "put"),
            ("下载文件", "get"),
            ("显示目录", "ls"),
            ("新建目录", "mk"),
            ("删除目录", "rm"),
            ("切换目录", "cd"),
            ("退出", "logout"),
        ]

        ret = self.login()  # 登录
        if ret:
            while True:
                print("\n-- 欢迎使用ftp客户端 --")
                for index, value in enumerate(option_list, start=1):
                    print("\t", index, value[0])

                choose = input('输入编号>>>:')
                if choose.isnumeric() and 1 <= int(choose) <= len(option_list):
                    if hasattr(self, option_list[int(choose) - 1][1]):
                        getattr(self, option_list[int(choose) - 1][1])()
                else:
                    print('编号输错了，请重新输入！')
        else:
            print('登录失败！')


if __name__ == "__main__":
    name = input('请输入账号>>>:')
    pwd = input('请输入密码>>>:')
    fc = FTPClient(name, pwd)
    fc.run()
