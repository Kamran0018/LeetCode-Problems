class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        right_sum=sum(nums)
        left_sum=0
        index=0
        for i in nums:
            right_sum=right_sum-i
            if(right_sum==left_sum):
                return index
                
            left_sum=left_sum+i
            index+=1
        return -1
    

        