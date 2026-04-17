# （1）面向对象和面向过程的区别,  并举例说明 (可以举生活中的案例)
'''
面向对象和面向过程都是解决问题的思想,面向对象是看问题中的对象有什么属性和什么方法,去构建几个类
面向过程是看问题中,看每一步顺序的执行
比如烤地瓜:
面向对象:创建地瓜类,地瓜类有属性,生熟,放什么调料,被烤了多少分钟,方法 烤地瓜的方法
面向过程:拿一个地瓜,进行烘烤,然后取出来
'''
# （2）说一说类和对象是什么？
'''
类:模板 比如:手机,  动物 ,生物 , 人,  学生 都是类
对象:实列    xm17  猫    狗    小张  小飞
'''
#
# ### 实操题
#
# （1）定义一个手机类，能开机、能关机、可以拍照。
class Phone(object):
    def start(self):
        print('开机')
    def shutdown(self):
        print('关机')
    def take_picture(self):
        print('拍照')

xm17pro = Phone()
xm17pro.start()
xm17pro.shutdown()
xm17pro.take_picture()

print('-'*20)
# （2）定义一个电脑类，并给电脑添加品牌、价格等属性，同时电脑能用于编程、看视频。
class Computer(object):
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price
    def code(self):
        print('i can code')
    def watch_video(self):
        print('i can watch video')

lenvov = Computer('联想', 9000)
print(lenvov.brand)
print(lenvov.price)
lenvov.code()
lenvov.watch_video()

print('-'*20)

# （3）尝试定义一个算法工程师类，同时使用`__init__()`初始化岗位名称、薪资金额等属性，
#    工作内容是每天摸鱼打代码，同时使用`__str__()`展示对象所拥有的所有信息。
class Algorithm_Positions(object):
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def work(self):
        print('每天摸鱼打代码')

    def work1(self):
        return '每天摸鱼打代码'

    def __str__(self):
        return f'工作岗位{self.name},薪资{self.salary},工作内容{self.work1()}'
    '''
    如果是self.work()
    结果:  每天摸鱼打代码
    工作岗位腾讯算法岗位,薪资3w,工作内容None
    '''

position = Algorithm_Positions('腾讯算法岗位','3w')
print(position)
print('-'*20)

# （4）类设计, 定义一个书本类 :
# 创建一个 Book 类，要求：
# 必需参数：title（书名）、author（作者）
# 默认参数：price（价格，默认为0）、is_available（是否可借，默认为True）
# 方法：display_info() 显示图书信息
class Book(object):
    def __init__(self,title, author, price=0,is_available=True):
        self.title = title
        self.author = author
        self.price = price
        self.is_available = is_available

    def display_info(self):
        print(f'书名:{self.title},作者:{self.author},价格:{self.price},是否可以外借:{self.is_available}')

book1 = Book('超飞流浪记','超飞',price=99)
book1.display_info()
print('-'*20)

# （5）完成课堂案例, 烤地瓜案例:
'''
    需求: 实现一个烤地瓜类🍠
    # 属性
      cook_time  拷的时间
      cook_state 生熟状态
      condiments 调料列表 []

    # 方法
      添加调料
      烘烤
'''
class Cock_Potato(object):
    def __init__(self,cook_time,cook_state='生的',condiment='孜然'):
        self.cook_time = cook_time
        self.cook_state = cook_state
        self.condiments = [condiment]

    def add_condiment(self,condiment):
        self.condiments.append(condiment)
        print(f'添加的调料为:{condiment},目前的调料表为:{self.condiments}')

    def cook(self):
        if self.cook_time>12:
            self.cook_state = '烤焦了'
        elif self.cook_time >10:
            self.cook_state = '烤熟了'
        elif self.cook_time >6:
            self.cook_state= '半生不熟'
        elif self.cook_time <= 6:
            self.cook_state = '生的'
        print(f'烤了{self.cook_time}分钟,烤完之后状态为{self.cook_state}')


cook_potato = Cock_Potato(8)
cook_potato.add_condiment('香辣')
cook_potato.cook()

#
# （6）完成课堂案例, 学生和班级案例:
class Students(object):
    def __init__(self, name, chinese, math, english):
        self.name = name
        self.chinese = chinese
        self.math = math
        self.english = english

    def show(self):
        print(f'姓名:{self.name},语文:{self.chinese},评分{self.rating(self.chinese)},数学:{self.math},评分{self.rating(self.math)},英语:{self.english},评分{self.rating(self.english)}')

    def rating(self,score):
        if score > 90:
            return 'A'
        elif score > 80:
            return 'B'
        elif score > 70:
            return 'C'
        else:
            return 'D'

class Class_Stu(object):
    def __init__(self,name):
        self.name = name
        self.students = []

    def add(self,stu):
        self.students.append(stu)

    def show_all(self):
        print(f'班级名称:{self.name}')
        for i in self.students:
            i.show()


s1 = Students('小聪',100,100,100)
s2 = Students('小笨',60,59,77)
s3 = Students('小努力',99,99,100)

class1 = Class_Stu('AI大模型6期')

'''
没有添加数据啊
'''
class1.add(s1)
class1.add(s2)
class1.add(s3)

class1.show_all()
print('-'*20)
# (7) 变体综合练习:
#
# ```
# 你正在开发一个植物生长跟踪系统，需要实现一个植物类，能够模拟植物生长过程和受到的照料:
# 根据提供的属性与方法，请实现以下功能：
#
# 属性
# - growth_days - 生长天数
# - growth_state - 生长状态（种子、发芽、幼苗、开花、结果）
# - care_methods - 添加的养料列表
#
# 方法
# - grow() - 植物生长
#   用户根据意愿设定生长天数
#   判断天数在哪个区间，修改生长状态
#
# - add_care() - 添加养料
#   记录添加的养料, 将用户添加的养料存储起来
#
# - 显示对象信息
#   显示总生长天数，当前生长状态，已经添加了哪些养料

# 状态转换规则
# - 0-7天：种子
# - 7-14天：发芽
# - 14-30天：幼苗
# - 30-60天：开花
# - 60天以上：结果
class Plants(object):
    def __init__(self):
        self.growth_days = 0
        self.growth_state = ''
        self.care_methods = []

    def grow(self,growth_days):
        self.growth_days = growth_days
        if 0 <= growth_days <= 7:
            self.growth_state = '种子'
        elif growth_days <= 14:
            self.growth_state = '发芽'
        elif growth_days <= 30:
            self.growth_state = '幼苗'
        elif growth_days <= 60:
            self.growth_state = '开花'
        elif growth_days > 60:
            self.growth_state = '结果'
        print(f'生长了:{self.growth_days},状态为:{self.growth_state},施加了{self.care_methods}')
    def add(self,nutrient):
        self.care_methods.append(nutrient)
        print(f'添加的养料为:{nutrient},现在的养料为:{self.care_methods}')

    def show(self):
        print(f'已经生长了:{self.growth_days},现在的状态为:{self.growth_state},用了{self.care_methods}养料')

plant1 = Plants()
plant1.add('粪土')
plant1.add('氮肥')
plant1.add('磷肥')
plant1.grow(5)
plant1.grow(10)
plant1.grow(30)
plant1.grow(50)
plant1.grow(100)


plant1