# 2. Write a program which accept string from user and count number of 
# small characters. 
# Input :   “Marvellous” 
# Output :  9

def CountSmall(BaseStr):
    SmallCnt = int(0)
    for i in BaseStr:
        if (i >= 'a' and i <= 'z'):
            SmallCnt += 1

    return SmallCnt

def CountCapital(BaseStr):
    LargeCnt = int(0)
    for i in BaseStr:
        if (i >= 'A' and i <= 'Z'):
            LargeCnt += 1

    return LargeCnt

def DiffInCases(BaseStr):
    freq = 0
    CntOfLarge = CountCapital(BaseStr)
    CntOfSmall = CountSmall(BaseStr)

    freq = CntOfSmall - CntOfLarge

    return freq

def main():
    RawStr = str(input())
    Cnt = DiffInCases(RawStr)

    print("Difference in Freq of both cased Letters is :",Cnt)

if __name__ == "__main__" :
    main() 