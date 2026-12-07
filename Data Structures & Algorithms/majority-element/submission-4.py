class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        majority = len(nums) // 2
        for num in set(nums):
            if nums.count(num) > majority:
                return num
