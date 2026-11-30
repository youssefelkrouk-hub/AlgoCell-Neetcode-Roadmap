class PrefixSum:
    def __init__(self, nums):
        self.nums = nums
        self.prefix = self.build_prefix_sum_sur_place()

    def build_prefix_sum(self):
        if not self.nums:
            return []

        prefix_sum = [0] * len(self.nums)
        prefix_sum[0] = self.nums[0]
        for i in range(1, len(self.nums)):
            prefix_sum[i] = prefix_sum[i - 1] + self.nums[i]
        return prefix_sum

    def build_prefix_sum_sur_place(self):
        # Transform self.nums directly in O(1) extra space
        for i in range(1,len(self.nums)):
            self.nums[i]+=self.nums[i-1]

    def sum_range(self, left, right):
        # If left == 0, the range starts at index 0, so no subtraction is needed
        if left == 0:
            return self.prefix[right]
        return self.prefix[right] - self.prefix[left - 1]


numbers = [2, 4, 6, 8]
ps = PrefixSum(numbers)

print(ps.prefix)  # Output: [2, 6, 12, 20]

range_sum = ps.sum_range(1, 3)
print(range_sum)  # 4 + 6 + 8 = prefix[3] - prefix[0] = 20 - 2 = 18 (O(1) lookup)