class Solution(object):
    def FirstLast(self,nums,target):
        first=-1
        last=-1
        for i in range(len(nums)):
            if nums[i]==target:
                if first==-1:
                    first=i
                last=i
        return[first,last]
s=Solution()
nums=[1,2,3,8,8,10]
print(s.FirstLast(nums,8))
