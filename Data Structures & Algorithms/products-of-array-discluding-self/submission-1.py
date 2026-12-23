class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = []
        leftprod = nums[0]
        for i in range(len(nums)):
            if i == 0:
                left.append(1)
            else:
                left.append(leftprod)
                leftprod = nums[i] * leftprod
        right = len(nums) * [0]
        rightprod = nums[-1]
        for j in range(len(nums) - 1, -1, -1):
            if j == len(nums)-1:
                right[j] = 1
            else:
                right[j] = rightprod
                rightprod = nums[j] * rightprod
        products = []
        for k in range(len(left)):
            products.append(left[k] * right[k])
        return products


                