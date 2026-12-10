class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        maps={}
        for i in nums:
            if i in maps:
                maps[i] +=1
            else:
                maps[i] = 1
        for key,value in maps.items():
            if value >1:
                return True
        return False
         