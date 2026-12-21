# 2. Write a program which accept string from user and count number of 
# small characters. 
# Input :   “Marvellous” 
# Output :  9

def CountSmall(BaseStr):
    Count = int(0)
    for i in BaseStr:
        if (i >= 'a' and i <= 'z'):
            Count += 1

    return Count

def main():
    RawStr = str(input())
    Cnt = CountSmall(RawStr)

    print("No. of Small Cased Letters is :",Cnt)

if __name__ == "__main__" :
    main() 