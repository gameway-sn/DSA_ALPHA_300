class Solution:
    def firstNonRepeating(self, arr): 
        # code here
        
        h = {}
        
        for n in arr:
            h[n] = 1 + h.get(n, 0)
            
        for n in arr:
            if h[n] == 1:
                return n
        
        return 0

