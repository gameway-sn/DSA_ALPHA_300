class Solution():
    def longestString(self, words):
        # code here
        
        s = set(words)
        #print(s)
        r = ''
        for w in words:
            l = len(w)
            for i in range(0, len(w)):
                #print(w[0:i+1], r)
                if w[0:i+1] in s:
                    if len(r) < len(w[0:i+1]):
                        r = w[0 : i+1]
                    elif len(r) == len(w[0 : i+1]) and w[0: i+1] < r:
                        r = w[0 : i+1]
                else:
                    break
            
        
        return r

