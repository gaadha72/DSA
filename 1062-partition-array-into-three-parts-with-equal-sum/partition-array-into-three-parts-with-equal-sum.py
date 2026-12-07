class Solution(object):
    def canThreePartsEqualSum(self, arr):
        sums=sum(arr)
        if sums%3!=0:
            return False
        target=sums//3
        current=0
        count=0

        for i in range (len(arr)):
            current+=arr[i]
            if target==current:
                count+=1
                current=0
                if count==2 and i<len(arr)-1:
                    return True
        return False

        
        
        































































        