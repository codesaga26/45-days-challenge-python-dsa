def fourSum(nums, target):
    nums.sort()
    n = len(nums)

    result = []

    for i in range(n-3):
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        for j in range(i+1, n-2):
            if j > i + 1 and nums[j] == nums[j-1]:
                continue

            low = j+1
            high = n-1

            while low < high:
                total = nums[i] + nums[j] + nums[low] + nums[high]

                if total < target:
                    low += 1
                elif total > target:
                    high -= 1
                else:
                    result.append([nums[i], nums[j], nums[low], nums[high]])
                    low += 1
                    high -= 1
                    while low < high and nums[low] == nums[low - 1]:
                        low += 1

    return result

nums = [1, -2, 3, 5, 7, 9]
target = 7

print(fourSum(nums, target))


from itertools import combinations
import random

for _ in range(10000):
    arr = [random.randint(-5, 5) for _ in range(random.randint(0, 9))]
    t = random.randint(-10, 10)

    expected = sorted({c for c in combinations(sorted(arr), 4) if sum(c) == t})
    got = sorted(tuple(q) for q in fourSum(arr[:], t))

    if got != expected:
        print("FAILED:", arr, t, "got", got, "expected", expected)
        break
else:
    print("All passed 🎉")