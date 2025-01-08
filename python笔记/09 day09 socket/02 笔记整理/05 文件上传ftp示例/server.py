#!/usr/bin/env python3
# author: Alnk(李成果)
import socket
import struct
import json
import os


class FTPServer(object):
    """ftp服务端"""
    ip = '127.0.0.1'
    server_port = 8800

    def get_socket(self):
        sock = socket.socket()
        sock.bind((self.ip, self.server_port))
        sock.listen(5)
        return sock

    def run(self):
        sock = self.get_socket()
        print('server is waiting...')
        conn, _ = sock.accept()

        while 1:
            # 获取4个字节，即信息字典的字节长度
            length_park = conn.recv(4)
            length = struct.unpack('i', length_park)[0]

            # 接收信息字典
            info_bites = conn.recv(length)
            info = json.loads(info_bites)
            print('客户端传递的信息字典:', info)

            cmd = info.get('action')
            if hasattr(self, cmd):
                getattr(self, cmd)(info, conn)
            else:
                print('客户端传递过来的信息字典有问题')

    def put(self, info, conn):
        filename = info.get('filename')
        file_size = info.get('file_size')

        # 循环接收客户端传递的文件
        if not os.path.isdir("db"):
            os.mkdir("db")

        with open("db/" + filename, 'wb') as f:
            recv_data_len = 0
            while recv_data_len < file_size:
                line = conn.recv(1024)
                f.write(line)
                recv_data_len += len(line)

    def download(self, info):
        """
        处理用户下载请求
        :return:
        """
        pass


if __name__ == '__main__':
    fs = FTPServer()
    fs.run()
