def add_numbers(a, b):
    """
    返回两个数的和

    参数:
    a (int/float): 第一个数字
    b (int/float): 第二个数字

    返回:
    int/float: a 和 b 的和
    """
    return a + b


# 示例使用
if __name__ == "__main__":
    # 测试函数
    result = add_numbers(5, 3)
    print(f"5 + 3 = {result}")

    # 更多测试用例
    print(f"10 + 20 = {add_numbers(10, 20)}")
    print(f"-5 + 8 = {add_numbers(-5, 8)}")
    print(f"3.14 + 2.71 = {add_numbers(3.14, 2.71)}")