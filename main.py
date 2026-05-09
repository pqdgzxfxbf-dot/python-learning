# 模拟全局：当前登录用户，None 代表未登录
current_user = None


# 1. 写一个 登录验证装饰器
def login_required(func):
    def wrapper(*args, **kwargs):
        # 核心校验：判断有没有登录
        global current_user
        if current_user is None:
            print("❌ 未登录，请先登录！跳转登录页面...")
            return  # 直接拦截，不执行原函数

        # 已登录，放行，执行原本的业务函数
        return func(*args, **kwargs)

    return wrapper


# 2. 模拟业务函数：需要登录才能用的功能
@login_required
def personal_center():
    print("✅ 进入个人中心，展示你的个人信息")


@login_required
def order_list():
    print("✅ 展示你的全部订单列表")


# 3. 模拟登录、退出登录函数
def login(username):
    global current_user
    current_user = username
    print(f"✅ 登录成功，欢迎 {username}")


def logout():
    global current_user
    current_user = None
    print("✅ 已退出登录")


# ========== 测试流程 ==========
if __name__ == "__main__":
    # 情况1：未登录，直接访问功能
    print("--- 未登录访问 ---")
    personal_center()
    order_list()

    # 情况2：登录之后再访问
    print("\n--- 登录后访问 ---")
    login("小明")
    personal_center()
    order_list()

    # 情况3：退出登录再访问
    print("\n--- 退出后访问 ---")
    logout()
    personal_center()