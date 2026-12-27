class Solution:
    def minSubArrayLen(self, target, nums):
        left = 0
        total = 0
        ans = float('inf')
        for right, n in enumerate(nums):
            total += n
            while total >= target:
                ans = min(ans, right-left+1)
                total -= nums[left]
                left += 1
        return 0 if ans == float('inf') else ans