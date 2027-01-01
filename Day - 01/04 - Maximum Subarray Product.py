def maxProduct(nums):
    maximum = high = low = nums[0]

    for num in nums[1:]:
        options = (num, high * num, low * num)
        high = max(options)
        low = min(options)
        maximum = max(maximum, high)

    return maximum

nums = [4, 5, 3, 7, 1, 2]
print(maxProduct(nums))

nums = [-5, 0, -2]
print(maxProduct(nums))