from . import index_blu
from flask import render_template,g,request,flash,redirect,url_for
from .models import Student
from application import db

@index_blu.route("/")
def index():
    """学生列表"""

    # 获取学生列表数据
    g.student_list = Student.query.all()
    return render_template("index.html")

@index_blu.route("/add_student", methods=["GET","POST"])
def add_student_form():
    """显示添加表单"""
    if request.method == "POST":
        """接受post数据"""
        name = request.form.get("name")
        class_number = request.form.get("class_number")
        age = request.form.get("age")
        sex = request.form.get("sex")

        """验证数据"""
        if len(name) < 2:
            # g.error = "名字长度不一致!"
            # 1. 闪现信息的使用,设置闪现信息
            flash("名字长度不一致!")
            return redirect("/add_student")

        """保存数据"""
        student = Student(
            name=name,
            class_number=class_number,
            age=age,
            sex=True if sex == '1' else False
        )

        db.session.add(student)
        db.session.commit()

        return redirect("/")

    return render_template("add.html")



