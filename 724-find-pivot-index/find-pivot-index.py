class Solution(object):
    def pivotIndex(self, nums): 
        sums=0  
        for k in range(0,(len(nums))):
            sums+=nums[k]
        left=0
        for i in range(len(nums)):
            right=sums-left-nums[i]
            if left==right:
                return i
            left+=nums[i]
        return -1


        
        
        