class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        output = [1] * n

        # First pass: Calculate left products
        prefix = 1
        for i in range(n):
            output[i] = prefix
            prefix *= nums[i]

        # Second pass: Calculate right products
        suffix = 1
        for i in range(n - 1, -1, -1):
            output[i] *= suffix
            suffix *= nums[i]

        return output