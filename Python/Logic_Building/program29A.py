# 1. Accept Character from user and check whether 
# it is alphabet or not (A-Z a-z)

# Input :  F 
# Output :  TRUE 

# Input :  & 
# Output :  FALSE 
 
# Psuedo code in C :

# typedef int BOOL; 
# BOOL ChkAlpha(char ch) 
# { 
# // Apply condition to check whether it is alphabet or not. 
# } 
# int main() 
# { 
# char cValue = ‘\0’; 
# BOOL bRet = FALSE; 
# printf(“Enter the character”); 
# scanf(“%c”,&cValue); 
# bRet = ChkAlpha(cValue); 
# if(bRet == TRUE) 
# { 
# printf(“It is Character”); 
# } 
# else 
# { 
# printf(“It is not a Character”); 
# } 
# return 0; 
# }
"""
 chr() func converts number to character
 ord() func convrts chr to no
"""

def ChkAlpha(ch):

    if(len(ch) != 1):
        return("Please enter valid input")
    
    Flag = False
    if((ord(ch) >= 65 and ord(ch) <= (65 + 26)) or
       (ord(ch) >= 97 and ord(ch) <= (97 + 26))):
        Flag = True

    return Flag

def main():
    Value = input("Enter Alphabet :")
    Ret = ChkAlpha(Value)
    print(Ret)

if __name__ == "__main__":
    main()
