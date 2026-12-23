class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        left = len(nums) * [0]
        leftprod = 1
        for i in range(len(nums)):
            left[i] = leftprod
            leftprod *= nums[i]



        right = len(nums) * [0]
        rightprod = 1
        for j in range(len(nums)-1,-1,-1):
            right[j] = rightprod
            rightprod *= nums[j]
        products = []
        for k in range(len(left)):
            products.append(left[k] * right[k])
        return products

        