#!/usr/bin/env python3
# author: Alnk(李成果)
import os
import sys


sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# print(sys.path)
from server.core.main import run


if __name__ == '__main__':
    run()
