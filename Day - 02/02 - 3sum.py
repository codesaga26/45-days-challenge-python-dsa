def threeSum(nums):
    nums.sort()
    n = len(nums)
    triplets = []
    for i in range(n):
        if i > 0 and nums[i] == nums[i-1]:
            continue

        low = i + 1
        high = n - 1

        while low < high:
            sum_zero = nums[i] + nums[low] + nums[high]

            if sum_zero < 0:
                low += 1
            elif sum_zero > 0:
                high -= 1
            else:
                triplets.append([nums[i], nums[low], nums[high]])
                low += 1
                high -= 1
                while low < high and nums[low] == nums[low - 1]:
                    low += 1
        

    return triplets

nums =  [2, -2, 0, 3, -3, 5]
print(threeSum(nums))