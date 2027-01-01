def majorityElementTwo(nums):
    limit = len(nums)//3

    a = b = None
    count_a = count_b = 0

    for num in nums:
        if num == a:
            count_a += 1
        elif num == b:
            count_b += 1
        elif count_a == 0:
            a, count_a = num, 1
        elif count_b == 0:
            b, count_b = num, 1
        else:
            count_a -= 1
            count_b -= 1
        
    return [x for x in (a, b) if x is not None and nums.count(x) > limit]
    
nums = [1, 2, 1, 1, 3, 1, 2]
print(majorityElementTwo(nums))

nums = [1, 2, 1, 1, 3, 2, 2]
print(majorityElementTwo(nums))