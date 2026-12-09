class Solution(object):
    def mccarthy(self,n):
       
        if(n>100):
            return n-10
        
        return self.mccarthy(self.mccarthy(n+11))

s=Solution()
n=120
print(s.mccarthy(n))  