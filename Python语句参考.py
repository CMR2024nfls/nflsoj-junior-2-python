#1、输入一个字符串
a=input()

#2、输入一个整数
a=int(input())

#3、输入一个浮点数-小数
a=float(input())

#4、一行输入多个字符串，空格隔开(两种)
a,b,c=input().split()
a,b,c=map(str,input().split())

#5、一行输入多个整数，空格隔开
a,b,c=map(int,input().split())

#6、一行输入多个浮点数，空格隔开
a,b,c=map(float,input().split())

#7、输入字符串属性列表(两种)
list1=input().split()
list1=list(map(str,input().split()))

#8、输入整数属性列表
list1=list(map(int,input().split()))

#9、输入浮点数属性列表
list1=list(map(float,input().split()))

#10、单语句一行输出多个内容，空格隔开，无格式化要求
print(a,b,c)

#11、多语句一行输出，空格隔开
print(a,end=' ')
print(b)

#12、格式化输出，三变量，空格隔开
print('{} {} {}'.format(a,b,c))

#13、格式化输出，占位符与变量未一一对应，使用参数序号
print('{1} {0} {1}'.format(a,b))

#14、格式化输出，小数精度，两位小数
print('{:.2f}'.format(a))

#15、四则运算，b和c中有一浮点数，返回浮点数结果，a属性为浮点数
a=b+c
a=b-c
a=b/c#返回浮点数属性结果，a属性为浮点数
a=b*c
a=b//c#整除，获取商
a=b%c#取模，获取余数
a=b**c#乘方，如b的平方 b**2 b的立方 b**3

#16、字符串连接符，a结果为'111222'
b,c='111','222'
a=b+c

#17、字符串重复运算符，b结果为'abcabcabc'
a='abc'
b=a*3

#18、字符串索引号，b结果为'A'，c结果为'E'
a='ABCDE'
b=a[0]
c=a[-1]

#19、字符串切片，左闭右开原则，[起始:结束:步长]，0开始递增(左-右)，-1开始递减(右-左)
a='ABCDEFG'
b=a[1:4]#结果为'BCD'
c=a[2:6:2]#结果为'CE'
d=a[::-1]#结果为'GFEDCBA'也就是字符串反转

#20、列表元素读取和更新使用索引号
list1=[1,2,3,4,5,6]#列表
a=list1[2]#a结果为3
list1[3]='ccc'#list1列表更新为[1,2,3,'ccc',5,6]

#21、变量交换
a,b=b,a

#22、返回列表长度
list1=[1,2,3,4]
b=len(list1)#b结果为4

#23、列表追加函数
list1.append(input().split())#追加输入字符串属性列表
list1.append(list(map(int,input().split())))#追加输入整数属性列表
list1.append(list(map(float,input().split())))#追加输入浮点数属性列表
list1.append(30)#追加一个整数
list1.append(3.14)#追加一个浮点数
list1.append('aaa')#追加一个字符串
list1.append([1,'aa',True,2.34])#追加一个列表

list1.extend(input().split())#追加输入字符串属性列表，拆开追加
list1.extend(list(map(int,input().split())))#追加输入整数属性列表，拆开追加
list1.extend(list(map(float,input().split())))#追加输入浮点数属性列表，拆开追加
list1.extend('aaa')#追加输入字符串，字符串会拆为单个字符追加
list1.extend([1,'aa',True,4.345])#追加一个列表，拆开追加

#24、返回最大值最小值函数
a,b,c=10,30,20
list1=[56,37,90]
d=max(a,b,c)#结果为30
e=max(list1)#结果为90
f=min(a,b,c)#结果为10
g=min(list1)#结果为37

#25、序列的统计函数，返回指定内容个数
list1=[1,2,3,3,2,3,5,6,3,7]
a=list1.count(3)#结果为4

b='abcdbcdbb'
c=b.count('b')#结果为4

#26、返回序列中指定内容首次出现索引号，左-右索引号
list1=[1,2,3,3,2,3,5,6,3,7]
a=list1.index(3)#结果为2

b='abcdbcdbb'
c=b.index('b')#结果为1

#27、列表升序，无返回值，不能放入print()内使用，直接作用于列表本身
list1.sort()

#28、列表逆序，无返回值，不能放入print()内使用，直接作用于列表本身
list1.reverse()

#29、程序内建立元组
tup1=()#建立空元组
tup1=(1,)#建立一个元素的元组，逗号不可以省略

#30、交互界面输入建立元组
tup1=tuple(input().split())#建立字符串属性元素的元组
tup1=tuple(map(int,input().split()))#建立整数属性元素的元组
tup1=tuple(map(float,input().split()))#建立浮点数属性元素的元组

#31列表和元组之间的转换
tup1=tuple(list1)#列表list1转换为元组tup1
list1=list(tup1)#元组tup1转换为列表list1

#32、转换为集合(集合特点：没有重复项，次序随机)
set1=set(str1)#字符串转换为集合
set1=set(list1)#列表转换为集合
set1=set(tup1)#元组转换为集合

#33、字典格式
dic1={1:'11','2':22,(1,2,3):[4,5,6],'布尔值':True}

#34、字典更新
dic1={1:'a',2:22}
dic1[1]=11#字典更新为{1:11,2:22}，键名存在更新键值
dic1[3]=33#字典更新为{1:11,2:22,3:33}，键名不存在追加新的键值对
dic1.setdefault(1,'ccc')#键名存在，字典不做更新
dic1.setdefault(4,'ccc')#键名不存在，字典追加新的键值对，结果为{1:11,2:22,3:33,4:'ccc'}

#35、divmod()函数
a,b=5,2
print(divmod(a,b))#divmod()函数返回的结果是一个元组，内部两个元素，一个是商，一个是余数。(2,1)

#36、Python中一个变量在一个连续取值范围的表示方式
10<=a<=30#变量a在10到30(包含10和30)之间

#37、单分支结构
if 条件:
    条件成立执行代码
分支完成后执行的代码

#38、双分支机构
if 条件:
    条件成立执行代码
else:
    条件不成立执行代码
分支完成后执行的代码

#39、多分支结构(多分支下，从上往下，只要走通一个条件，其他条件分支不再判断)
if 条件一:
    条件一成立执行代码
elif 条件二:
    条件二成立执行代码
elif 条件三:
    条件三成立执行代码
else:                           #这个分支可以忽略
    以上条件都不成立执行代码
分支完成后执行的代码

#40、分支嵌套（也可以是多分支）
if 外部条件:
    if 内部条件1:
        外部条件和内部条件1都成立执行代码
    else:
        外部条件成立，但是内部条件1不成立执行代码
    外部条件成立，内部分支条件1之后执行代码
else:
    if 内部条件2:
        外部条件不成立，但是内部条件2成立执行代码
    else:
        外部条件不成立并且内部条件2不成立执行代码
    外部条件不成立，内容分支条件2之后执行代码
外部条件分支之后执行代码






 
