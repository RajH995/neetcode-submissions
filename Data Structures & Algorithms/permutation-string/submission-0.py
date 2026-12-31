class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:


        if len(s2) < len(s1):
            return False 

        
        hash1 = {}

        hash2 = {}

        for x in s1:
            hash1[x] = hash1.get(x, 0) + 1
        
        l, r = 0, len(s1)-1


        for i in range(l, r+1, 1):
            hash2[s2[i]] = hash2.get(s2[i], 0) + 1

        while r < len(s2):
            if hash1 == hash2:
                return True
            else:
                if hash2[s2[l]] == 1:
                    del hash2[s2[l]]
                else:
                    hash2[s2[l]] -= 1
                l += 1
                r += 1
                if r < len(s2):
                    hash2[s2[r]] = hash2.get(s2[r], 0) + 1
                
        
        return False
            
        
        


        