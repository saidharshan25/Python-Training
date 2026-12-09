nums = [0, 3, 0, 5, 8, 0]
non_zeros = []
for num in nums:
    if num != 0:
        non_zeros.append(num)
zeros = [0] * (len(nums) - len(non_zeros))
result = non_zeros + zeros
print(result)