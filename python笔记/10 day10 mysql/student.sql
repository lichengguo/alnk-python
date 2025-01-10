create table student(
	id    int        unsigned auto_increment primary key comment '主键学号',
	name  char(20) comment '姓名',
	sex   int comment '性别',
	class int comment '班级',
	age   int        unsigned comment '年龄',
	description      varchar(500) null default null
) engine=innodb comment='学生表';

insert into student(name, sex, class, age, description) values('张三', 1, 101, 18, '这是一个男学生');
insert into student(name, sex, class, age, description) values('李四', 1, 101, 18, '人生自古谁无死');
insert into student(name, sex, class, age, description) values('李蕾', 2, 101, 18, '这是一个女学生');