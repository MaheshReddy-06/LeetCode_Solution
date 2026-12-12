class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first = second = 0
        for num in nums:
            v = abs(num)
            if v > first:
                second = first
                first = v
            elif v > second:
                second = v
        return first * second *100000