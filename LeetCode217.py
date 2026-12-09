class Solution(object):
    def containsduplicate(self,nums):
        seen={}
        for num in nums:
            if num in seen:
                return True
            seen[num]=1

        return false
s=Solution()
nums=[1,2,3,1]
print(s.containsduplicate(nums))