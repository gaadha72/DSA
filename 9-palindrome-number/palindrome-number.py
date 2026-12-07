class Solution(object):
    def isPalindrome(self, x):
        rev=0
        org=x
        
        while x>0:
            n=x%10
            rev=rev*10+n
            x=x//10

        if org==rev:
            return True
        else:
            return False
        

    