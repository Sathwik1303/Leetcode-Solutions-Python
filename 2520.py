class Solution(object):
    def countDigits(self, num):
        count=0
        check=num
        while num>0:
            sin=num%10
            if check%sin==0:
                count+=1
            num=num/10
        return count
        