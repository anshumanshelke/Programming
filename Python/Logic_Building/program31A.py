# 1.Write a program which accept string from user 
# and count number of 
# capital characters. 
# Input :   
# Output :  
# “Marvellous Multi OS” 
# 4

def CountCapital(BaseStr):
    Count = int(0)
    for i in BaseStr:
        if (i >= 'A' and i <= 'Z'):
            Count += 1

    return Count

def main():
    RawStr = str(input())
    Cnt = CountCapital(RawStr)

    print("No. of Capital Letters is :",Cnt)

if __name__ == "__main__" :
    main() 