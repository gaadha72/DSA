class Solution(object):
    def isAnagram(self, s, t):
        if len(s)!=len(t):
            return False
        
        count=[0]*26
        for i in s:
            count[ord(i)-ord('a')]+=1
        for i in t:
            count[ord(i)-ord('a')]-=1


        for j in count:
            if j!=0:
                return False
            
        return True
























        d1={}
        for i in s:
            d1[i]=d1.get(i,0)+1

        d2={}
        for j in t:
            d2[j]=d2.get(j,0)+1


        if d1==d2:
            return True
        else:
            return False





        arr=[0]*26

        




        