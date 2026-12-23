class Solution(object):
    def selfDividingNumbers(self, left, right):
        ans=[]
        for i in range(left,right+1):
            loo=i
            check=1
            while loo>0:
                sin=loo%10
                if (sin==0 or i%sin!=0):
                    check=0
                    break
                loo=loo/10
            if check==1:
                ans.append(i)
        return ans