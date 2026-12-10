class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        maps={}
        freq=[[] for i in range(len(nums)+1)]

        for i in nums:
            if i in maps:
                maps[i] +=1
            else:
                maps[i] =1
        for key,value in maps.items():
            freq[value].append(key)
        
        res=[]
        for i in range(len(freq)-1,0,-1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res




        