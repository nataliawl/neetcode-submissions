class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        for i in range(n):
            found = False
            for j in range(i , m + i ):
                if nums2[i] < nums1[j]:
                    print(nums1)
                    nums1[j + 1:] = nums1[j : len(nums1) - 1]
                    nums1[j] = nums2[i]
                    found = True
                    print(j)
                    print(nums1)
                    break

            if not found:     
                nums1[m+i] = nums2[i]
            
        
        