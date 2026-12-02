import time

users = {
    'user1': 'password1',
    'user2': 'password2',
    'user3': 'password3',
}

def login():
    username = input("请输入用户名: ")
    password = input("请输入密码: ")
    now = time.strftime("%Y-%m-%d %H:%M:%S")
    if username in users and users[username] == password:
        print(f"{now} - 登录成功")
        with open("login.log", "at") as f:
            f.write(f"{now} - {username} - 登录成功\n")
    else:
        print(f"{now} - 登录失败")
        with open("login.log", "at") as f:
            f.write(f"{now} - {username} - 登录失败\n")
        time.sleep(5)
        login()

login()
