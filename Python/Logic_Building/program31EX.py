# 3. Write a program which accept string 
# from user and display it inn 
# reverse order. 
# Input :   
# Output :  
# “MarvellouS” 
# “SuollevraM” 

def ReverseString(BaseStr):
    RevStr = BaseStr[::-1]

    return RevStr

def main():
    RawStr = str(input())
    Result = str()
    Result = ReverseString(RawStr)

    print(Result)

if __name__ == "__main__" :
    main() 