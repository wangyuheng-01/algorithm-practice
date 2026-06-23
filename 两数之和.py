"""
两数之和
给定一个整数数组 nums 和一个目标值 target，找出和为目标值的两个数的下标。
示例: nums = [2, 7, 11, 15], target = 9 → [0, 1]
"""
def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []

if __name__ == '__main__':
    nums = [2, 7, 11, 15]
    result = two_sum(nums, 9)
    print(f"输入: {nums}, target=9")
    print(f"输出: {result}")
    assert result == [0, 1]
    print("测试通过!")
