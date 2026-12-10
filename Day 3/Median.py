def find_median(nums):
    nums.sort()
    n = len(nums)
    mid = n // 2
    if n % 2 == 1:
        return nums[mid]
    else:
        return (nums[mid - 1] + nums[mid]) / 2
print("Median:", find_median([7, 1, 5, 3, 9]))
print("Median:", find_median([4, 1, 3, 2]))