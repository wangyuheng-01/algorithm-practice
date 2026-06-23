"""
二分查找
在有序数组中查找目标值，返回下标，未找到返回-1。
"""
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

if __name__ == '__main__':
    arr = [1, 3, 5, 7, 9, 11, 13]
    print(f"数组: {arr}")
    for target in [7, 2, 13, 1]:
        idx = binary_search(arr, target)
        print(f"查找 {target} → 下标: {idx}")
