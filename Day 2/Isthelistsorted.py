def is_sorted(nums):
    for i in range(len(nums) - 1):
        if nums[i] > nums[i + 1]:
            return False
    return True
print(is_sorted([10, 20, 30, 40]))
print(is_sorted([10, 30, 20]))