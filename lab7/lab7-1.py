class User:
    def __init__(self, name, pwd):
        self.name = name
        self.pwd = pwd


class Account:
    def __init__(self):
        self.user_list = []

    def login(self):
        print("\n--- 开始登录 ---")
        input_name = input("请输入用户名: ").strip()
        input_pwd = input("请输入密码: ").strip()

        for user in self.user_list:
            if user.name == input_name and user.pwd == input_pwd:
                return True
        return False

    def register(self):
        print(f"\n--- 注册新用户 ({len(self.user_list) + 1}) ---")
        while True:
            name = input("请输入注册用户名: ").strip()

            user_exist = False
            for user in self.user_list:
                if user.name == name:
                    user_exist = True
                    break

            if user_exist:
                print("用户名已存在，请更换。")
                continue

            if not name:
                print("用户名不能为空。")
                continue

            pwd = input("请输入注册密码: ").strip()
            if not pwd:
                print("密码不能为空。")
                continue

            new_user = User(name, pwd)
            self.user_list.append(new_user)
            print(f"用户 [{name}] 注册成功！")
            break

    def run(self):
        print("=== 系统启动：请先注册 2 个用户 ===")
        for _ in range(2):
            self.register()

        print("\n=== 系统进入登录环节 (3次机会) ===")
        for i in range(3):
            if self.login():
                print(">>> 登录成功！欢迎回来。")
                return
            else:
                remaining_times = 2 - i
                if remaining_times > 0:
                    print(f"用户名或密码错误，请重试。剩余机会: {remaining_times}")
                else:
                    print(">>> 3次尝试失败，账户已锁定。")


if __name__ == "__main__":
    obj = Account()
    obj.run()