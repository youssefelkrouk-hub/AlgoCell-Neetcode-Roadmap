class NumArray(object):

    def __init__(self, nums):
        self.nums=nums
        self.build_prefix_sum_sur_place()
    def build_prefix_sum_sur_place(self):
        # Transform self.nums directly in O(1) extra space
        for i in range(1,len(self.nums)):
            self.nums[i]+=self.nums[i-1]
        
    def sumRange(self, left, right):
        if left==0:
            return self.nums[right]
        return self.nums[right]-self.nums[left-1]
        
        


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)