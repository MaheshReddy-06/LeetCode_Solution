class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        n = len(numbers)
        l = 0
        r = n - 1
        while l < r:
            if numbers[l] + numbers[r] == target:
                return l+1,r+1
            elif numbers[l] + numbers[r] > target:
                r -= 1
            else:
                l += 1

        