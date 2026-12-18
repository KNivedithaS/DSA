class Solution(object):
    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: int
        """
        f = {}
        for x in s:
            f[x] = f.get(x, 0) + 1         
        l= 0
        has_odd = False
        for c in f.values():
            if c%2 == 0:
                l+=c
            else:
                l+=c-1 
                has_odd=True      
        if has_odd:
            l+=1
        return l
