class Solution(object):
    def FirstLast(self,nums,target):
        def findFirstIndex():
            low=0
            high=len(nums)-1
        
            while low<high:
                mid=low+(high-low)//2

                if nums[mid]==target:
                    ans=mid
                    high=mid-1
                elif nums[mid]<target:
                    low=mid+1
                else:
                    high=mid-1
            return ans

        def findSecondIndex():
            low=0
            high=len(nums)-1
        
            while low<high:
                mid=low+(high-low)//2

                if nums[mid]==target:
                    ans=mid
                    high=mid-1
                elif nums[mid]<target:
                    low=mid+1
                else:
                    high=mid-1
            return ans
        return[findFirstIndex(),findSecondIndex()]

s=Solution()
nums=[5,7,7,8,8,10]
target=8
print(s.FirstLast(nums,target))


            

          