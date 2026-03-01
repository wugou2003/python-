print('== 用户注册与登录系统v2 ==')
#获取用户信息+密码2次确认
username=input('请输入用户名：')
while True:
    password = input('请输入密码：')
    password_confirm= input(('请再次确认密码：'))
    if password == password_confirm:
        break
    else:
        print('两次密码不一致，请重新输入！')
#提示密码强度，但不强制失败
if len(password) < 8:
    print('提示：密码建议至少6位')
elif len(password) > 12:
    print('密码强度高')

gender=input('请输入性别（男/女/其他，直接回车则表示默认）：')
if gender =='':
    gender = '保密'

print('\n==注册成功==')
print('用户名：',username)
print('密码：','*' * len(password))
print('性别:',gender)
print('恭喜你成为系统第1位用户!')




