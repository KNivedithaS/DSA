class Solution:
    def romanToInt(self,str):
        r={'M':1000,'D':500,'C':100,'L':50,'X':10,'V':5,'I':1}
        prev,res=0,0
        for x in str[::-1]:
            if r[x]>=prev:
                res+=r[x]
            else:
                res-=r[x]
            prev=r[x]
        return res


