class Solution(object):
    def merge(self, nums1, m, nums2, n):
        list=[]
        for i in range(m):
            list.append(nums1[i])
        for j in range(n):
            list.append(nums2[j])

        for i in range(len(list)):
            for j in range(0,(len(list)-i-1)):
                if list[j]>list[j+1]:
                    list[j],list[j+1]=list[j+1],list[j]

        for i in range(len(list)):
            nums1[i]=list[i]
    
        
        