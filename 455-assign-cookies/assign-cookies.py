class Solution(object):
    def findContentChildren(self, g, s):
        count=0
        i=0
        j=0
        g.sort()
        s.sort()
        while i<len(g) and j<len(s):
            if s[j]>=g[i]:
                    i+=1
                    j+=1
                    count+=1
            else:
                j+=1
                    
        return count
        