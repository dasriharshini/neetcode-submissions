class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        mapS, mapT = {},{}
        for i in s:
            if i not in mapS:
                mapS[i] = 1
            else:
                mapS[i] += 1

        for i in t:
            if i not in mapT:
                mapT[i] = 1
            else:
                mapT[i] +=1
        
        return mapS == mapT


        


        