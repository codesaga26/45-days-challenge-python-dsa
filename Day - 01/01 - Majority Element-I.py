def majorityElement(nums):
    num = None
    count = 0

    for number in nums:
        if count == 0:
            num = number
            
        if number == num:
            count += 1
        
        else:
            count -= 1
    
    return num if nums.count(num) > len(nums)//2 else None

# test 1
nums = [7, 0, 0, 1, 7, 7, 2, 7, 7]
print(majorityElement(nums))

# test 2
nums = [1, 1, 1, 2, 1, 2]
print(majorityElement(nums))
