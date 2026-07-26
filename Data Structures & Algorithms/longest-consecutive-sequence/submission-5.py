class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        newNum = set(nums)
        longest = 0
        
        for num in newNum:
            if num - 1 not in newNum:
                length = 1

                while num+length in newNum:
                    length += 1
                
                longest = max(longest, length)
        
        return longest






