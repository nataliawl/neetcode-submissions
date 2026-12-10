class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        pom_set = set(nums)
        k = 0
        for num in pom_set:
            count = nums.count(num)
            while count != 1:
                nums.remove(num)
                count -= 1
        return len(pom_set)
