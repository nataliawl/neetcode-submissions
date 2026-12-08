class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        num_zero = nums.count(0)
        num_one = nums.count(1)
        num_two = nums.count(2)

        for i in range(num_zero):
            nums[i] = 0
        for i in range(num_one):
            nums[num_zero + i] = 1
        for i in range(num_two):
            nums[num_zero + num_one + i] = 2