def nextPermutation(nums):
    n = len(nums)
    pivot = n - 2

    while pivot >= 0 and nums[pivot] >= nums[pivot + 1]:
        pivot -= 1

    if pivot >= 0:
        j = n - 1
        while nums[j] <= nums[pivot]:
            j -= 1

        nums[j], nums[pivot] = nums[pivot], nums[j]

    nums[pivot + 1:] = reversed(nums[pivot + 1:])

    return nums

nums = [1,2,3]
print(nextPermutation(nums))