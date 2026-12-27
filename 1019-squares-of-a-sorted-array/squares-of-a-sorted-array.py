class Solution(object):
    def sortedSquares(self, nums):
        list=[]
        for i in range (len(nums)):
            list.append(nums[i]**2)
        list.sort()
        return list

        