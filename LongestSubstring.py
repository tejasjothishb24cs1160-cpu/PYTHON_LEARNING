class Solution(object):
    def Longestsubstring(self,str1):
        left=0
        maxLength=0
        hashSet=set()

        for right in range(len(str1)):
            while str1[right] in hashSet:
                hashSet.remove(str1[left])
                left+=1

            hashSet.add(str1[right])

            maxLength=max(maxLength,right-left+1)
        return maxLength

str1="abcabcbb"
s=Solution()
print(s.Longestsubstring(str1))