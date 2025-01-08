#!/usr/bin/env python3
# author: Alnk(李成果)
# 计算环形面积和总周长
from math import pi


class Circle:
    """计算圆的面积和周长"""
    def __init__(self, r):
        self.r = r  # 半径

    def get_area(self):
        """
        面积
        @return:
        """
        area = pi * self.r * self.r
        return area

    def get_perimeter(self):
        """
        周长
        @return:
        """
        perimeter = 2 * pi * self.r
        return perimeter


class Ring:
    """计算环形面积和总周长"""
    def __init__(self, outer_r, inner_r):
        """
        @param outer_r: 外圈圆半径
        @param inner_r: 内圈圆半径
        """
        self.outer_r = outer_r
        self.inner_r = inner_r
        self.outer_circle = Circle(self.outer_r)
        self.inner_circle = Circle(self.inner_r)

    def get_area(self):         # 环形面积
        return self.outer_circle.get_area() - self.inner_circle.get_area()

    def get_perimeter(self):    # 总周长
        return self.outer_circle.get_perimeter() + self.inner_circle.get_perimeter()


r = Ring(5, 4)
print(r.get_area())         # 面积
print(r.get_perimeter())    # 总周长
