# 3. Write a program which accept string 
# from user and display it inn 
# reverse order. 
# Input :   
# Output :  
# “MarvellouS” 
# “SuollevraM” 

def ReverseString(BaseStr):
    RevStr = str()
    lenOfStr = int(len(BaseStr))

    for i in range((lenOfStr-1),-1,-1):
        RevStr = RevStr + BaseStr[i]

    return RevStr

def main():
    RawStr = str(input())
    Result = str()
    Result = ReverseString(RawStr)

    print(Result)

if __name__ == "__main__" :
    main() 