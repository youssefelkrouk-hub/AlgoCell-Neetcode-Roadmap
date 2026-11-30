class NumArray(object):

    def __init__(self, nums):
        self.nums=nums
        
    def sumRange(self, left, right):
        s=0
        for i in range(left,right+1):
            s+=self.nums[i]
        return s
        


# Your NumArray object will be instantiated and called as such:
nums=[2,4,0,5]
obj = NumArray(nums)
param_1 = obj.sumRange(left=1,right=3) # s=nums[1]+nums[3]=4+5=9 
print(param_1)

# complexity of this is O(n) / query