# 4. Write a program which accept string 
# from user and check whether 
# it contains vowels in it or not.

# nput :   “Demo” 
# Output :  TRUE 
# Input :   “marvellous” 
# Output :  TRUE
# Input :   “xyz” 
# Output :  False

def ChkVowel(BaseStr):
    Flag = False
    for i in BaseStr:
        if((i == 'a') or (i == 'e') or (i == 'i') or (i == 'o') or (i == 'u') or
           (i == 'A') or (i == 'E') or (i == 'I') or (i == 'O') or (i == 'U')):
            Flag =True

    return Flag

def main():
    RawStr = str(input())
    Result = ChkVowel(RawStr)

    print(Result)

if __name__ == "__main__" :
    main() 