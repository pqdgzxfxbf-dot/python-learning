import time


# 1. 定义装饰器
def timer(func):
    def wrapper(*args, **kwargs):  # *args, **kwargs 是为了兼容各种参数的函数
        start_time = time.time()  # 记录开始时间

        result = func(*args, **kwargs)  # 执行原函数

        end_time = time.time()  # 记录结束时间
        print(f"⏱️ 函数 [{func.__name__}] 运行耗时: {end_time - start_time:.4f} 秒")

        return result  # 把原函数的返回值交还回去

    return wrapper


# 2. 使用装饰器
@timer  # 相当于 say_hello = timer(say_hello)
def say_hello(name):
    time.sleep(1)  # 模拟耗时操作
    print(f"你好，{name}！")


@timer
def add_numbers(a, b):
    time.sleep(0.5)
    return a + b


# --- 测试 ---
if __name__ == "__main__":
    say_hello("导师")
    result = add_numbers(10, 20)
    print(f"计算结果: {result}")