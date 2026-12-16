class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        longest_length = 0
        
        for num in seen:
            length = 1
            index = num

            if index - 1 in seen:
                continue
            
            while index + 1 in seen:
                length += 1
                index += 1
            
            longest_length = max(longest_length, length)

        
        return longest_length