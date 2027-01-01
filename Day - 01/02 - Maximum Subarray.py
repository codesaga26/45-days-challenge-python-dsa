def maxSubArray(nums):
    maximum = nums[0]
    total = 0

    for num in nums:
        if total < 0:
            total = 0

        total += num
        maximum = max(total, maximum)

    return maximum

nums = [2, 3, 5, -2, 7, -4]
print(maxSubArray(nums))

nums = [-2, -3, -7, -2, -10, -4]
print(maxSubArray(nums))