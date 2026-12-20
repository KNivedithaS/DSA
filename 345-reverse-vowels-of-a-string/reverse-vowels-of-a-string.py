class Solution(object):
    def reverseVowels(self, s):
        """
        :type s: str
        :rtype: str
        """
        v=[]
        res=''
        for x in s:
            if x in 'AEIOUaeiou':
                v.append(x)
        i=-1
        for x in s:
            if x in 'AEIOUaeiou':
                res+=v[i]
                i-=1
            else:
                res+=x
        return res