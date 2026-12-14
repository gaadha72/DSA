class Solution(object):
    def isPalindrome(self, s):
        s=s.lower()
        c=""
        for i in s:
            if i.isalnum():
                c=c+i
        
        rev=""
        
        for i in range(len(c)):
            rev=c[::-1]
            

        if c==rev:
            return True
        else:
            return False
        
