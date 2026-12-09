class Solution(object):
    def Climb(self,n):
        if n==0 or n==1:
            return 1
        return self.Climb(n-1)+self.Climb(n-2)

s=Solution()
n=4
print(s.Climb(n))    