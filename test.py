def merge_sorted_arrays(arr1, arr2):
    """
    合并两个有序数组（非递减顺序）为一个新的有序数组

    参数:
    arr1 (list[int/float]): 第一个有序数组
    arr2 (list[int/float]): 第二个有序数组

    返回:
    list[int/float]: 合并后的有序数组
    """
    result = []
    i = j = 0

    # 双指针遍历两个数组，将较小的元素依次加入结果数组
    while i < len(arr1) and j < len(arr2):
        if arr1[i] <= arr2[j]:
            result.append(arr1[i])
            i += 1
        else:
            result.append(arr2[j])
            j += 1

    # 将剩余元素加入结果数组
    if i < len(arr1):
        result.extend(arr1[i:])
    if j < len(arr2):
        result.extend(arr2[j:])

    return result


# 测试用例
if __name__ == "__main__":
    # 测试 1：两个普通有序数组
    arr1 = [1, 3, 5, 7]
    arr2 = [2, 4, 6, 8]
    result = merge_sorted_arrays(arr1, arr2)
    print(f"合并 {arr1} 和 {arr2} => {result}")

    # 测试 2：包含重复元素
    arr1 = [1, 2, 2, 5]
    arr2 = [2, 3, 4]
    result = merge_sorted_arrays(arr1, arr2)
    print(f"合并 {arr1} 和 {arr2} => {result}")

    # 测试 3：一个数组为空
    arr1 = []
    arr2 = [1, 2, 3]
    result = merge_sorted_arrays(arr1, arr2)
    print(f"合并 {arr1} 和 {arr2} => {result}")

    # 测试 4：两个数组均为空
    arr1 = []
    arr2 = []
    result = merge_sorted_arrays(arr1, arr2)
    print(f"合并 {arr1} 和 {arr2} => {result}")

    # 测试 5：包含负数
    arr1 = [-3, -1, 0]
    arr2 = [-2, 1, 2]
    result = merge_sorted_arrays(arr1, arr2)
    print(f"合并 {arr1} 和 {arr2} => {result}")

    # 测试 6：包含浮点数
    arr1 = [1.1, 2.2, 3.3]
    arr2 = [1.5, 2.5]
    result = merge_sorted_arrays(arr1, arr2)
    print(f"合并 {arr1} 和 {arr2} => {result}")
