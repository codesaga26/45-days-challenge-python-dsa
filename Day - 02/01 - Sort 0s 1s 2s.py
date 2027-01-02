def sortZeroOneTwo(nums):
    low = mid = 0
    high = len(nums) - 1

    while mid <= high:  
        if nums[mid] == 0:
            nums[mid], nums[low] = nums[low], nums[mid]
            low += 1
            mid += 1

        elif nums[mid] == 1:
            mid += 1

        else:
            nums[high], nums[mid] = nums[mid], nums[high]
            high -= 1

        
    return nums

nums = [1, 0, 2, 1, 0]
print(sortZeroOneTwo(nums))

nums = [0, 0, 1, 1, 1]
print(sortZeroOneTwo(nums))