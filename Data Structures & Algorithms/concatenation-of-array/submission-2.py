class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        #1 approach
        # ans=[]
        # for i in range(2):
        #     for num in nums:
        #         ans.append(num)

        # return ans

        #2nd approach
        n=len(nums)
        ans=[0]*2*n
        for idx,val in enumerate(nums):
            ans[idx]=val
            ans[idx+n]=val
        return ans

        