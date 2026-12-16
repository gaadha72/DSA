class Solution(object):
    def lemonadeChange(self, bills):
        ten=0
        count=0
        for i in bills:
            if i==5:
                count+=1
            elif i==10:
                if count==0:
                    return False
                count-=1
                ten+=1
            else :
                if ten>=1 and count>=1:
                    ten-=1
                    count-=1
                elif count>=3:
                    count-=3
                else:
                    return False
        return True
            
