class NumArray(object):

    def __init__(self, nums):
        self.prefix=nums
        for i in range(1,len(nums)):
            nums[i]+=nums[i-1]
        
    def sumRange(self, left, right):
        if left==0:
            return self.prefix[right]
        return self.prefix[right]-self.prefix[left-1]
        
        


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)