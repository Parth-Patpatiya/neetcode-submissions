class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:

        ans=[]
        n=len(nums)
        for i in range(0,n,1):
            ans.append(nums[i])
        for i in range(0,n,1):
            ans.append(nums[i])
        return ans







