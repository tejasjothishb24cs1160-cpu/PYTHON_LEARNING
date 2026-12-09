class Solution(object):
    def __init__(self):
        self.stack=[]
        self.minStack=[]

    def push(self,val):
        self.stack.append(val)

        if not self.minStack or val<=self.minStack[-1]:
            self.minStack.append(val)

    def pop(self):
        if self.stack[-1]==self.minStack[-1]:
            self.minStack.pop()
        self.stack.pop()

    def top(self):
        return self.stack[-1]

    def getMin(self):
        return self.stack[-1][1]

s=Solution()
stack=["MinStack","push","push","push","getMin","pop","top","getMin"]
minStack=[[],[-2],[0],[-3],[],[],[],[]]
print(s.__init__())


































    