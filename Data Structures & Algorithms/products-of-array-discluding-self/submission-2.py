class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        solution = []
        
        current_prefix = 1
        for i in range(len(nums)):
            if i - 1 < 0:
                solution.append(current_prefix)
                continue

            current_prefix *= nums[i - 1]
            solution.append(current_prefix)

        current_suffix = 1
        for i in range(len(nums) - 1, -1, -1):
            if i + 1 >= len(nums):
                continue
            
            current_suffix *= nums[i + 1]
            solution[i] *= current_suffix
        
        return solution