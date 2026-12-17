# 2. Accept Character from user and 
# check whether it is capital or not (A-Z). 
# Input :  F 
# Output :  TRUE 
# Input :  d 
# Output :  FALSE 
"""
 chr() func converts number to character
 ord() func convrts chr to no
"""

def ChkAlpha(ch):
    Flag = False

    if(len(ch) != 1):
        return("Please enter valid input")

    if((ord(ch) >= 65 and ord(ch) <= (65 + 26))):
        Flag = True

    return Flag

def main():
    Value = input("Enter Alphabet :")
    Ret = ChkAlpha(Value)
    print(Ret)

if __name__ == "__main__":
    main()
