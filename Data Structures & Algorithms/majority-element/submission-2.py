import random

class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        majority = len(nums) // 2
        while True:
            choice = random.choice(nums)
            if nums.count(choice) > majority:
                return choice