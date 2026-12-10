class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        zero_count = nums.count(0)
        if zero_count > 1:
            return [0] * len(nums)

        nonzero_prod = 1
        for x in nums:
            if x != 0:
                nonzero_prod *= x

        prod_list = []
        for j in nums:
            if zero_count == 1:
                prod_list.append(nonzero_prod if j == 0 else 0)
            else:
                prod_list.append(nonzero_prod // j)

        return prod_list