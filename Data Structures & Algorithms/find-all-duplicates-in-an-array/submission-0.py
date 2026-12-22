class Solution:
    """
            0 1 2 3 4
    nums = [1,2,3,3,2]
                    i
    """
    def findDuplicates(self, nums: List[int]) -> List[int]:
        n=len(nums)
        duplicates=[]
        for i in range(n):
            # find correct idx
            cor_idx=nums[i]-1
            #keep swaping until cur i have correct value
            while nums[i] !=cor_idx and nums[cor_idx]!=cor_idx+1:
                nums[i],nums[cor_idx]=nums[cor_idx],nums[i]
                cor_idx=nums[i]-1
        for idx,val in enumerate(nums):
            if idx!=val-1:
                duplicates.append(val)
        return duplicates
        
