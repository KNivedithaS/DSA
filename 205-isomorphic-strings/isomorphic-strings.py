class Solution(object):
    def isIsomorphic(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        f={}
        res=''
        for i in range(len(s)):
            f[t[i]]=s[i]
        if len(f) != len(set(f.values())):
            return False
        for x in t:
            res+=f[x]
        return res==s
        