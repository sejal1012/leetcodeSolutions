class Solution:
    def checkString(self, s: str) -> bool:
        if(s.find("a") == -1 or s.find("b") == -1):
            return True
        counta = 0
        countb = 0
        for l in s:
            if(l == "a"):
                print(l, counta, countb)
                counta += 1
                if(countb>0):
                    return False
            if(l == "b"):
                countb += 1
        return True
