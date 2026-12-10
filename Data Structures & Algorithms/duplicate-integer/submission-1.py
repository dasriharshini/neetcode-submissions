class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        maps = {}
        for i in nums:
            if i not in maps:
                maps[i] = 1
            else:
                maps [i] +=1
        
        for i in maps:
            if maps[i] >1:
                return True
        
        return False

        