# 4. Accept Character from user and 
# check whether it is small case or not (a-z). 
# Input :  g 
# Output :  TRUE 
# Input :  D 
# Output :  FALSE
"""
 chr() func converts number to character
 ord() func convrts chr to no
"""

def ChkAlpha(ch):
    Flag = False

    if(len(ch) != 1):
        return("Please enter valid input")

    if((ord(ch) >= 97 and ord(ch) <= (97 + 26))):
        Flag = True

    return Flag

def main():
    Value = input("Enter Alphabet :")
    Ret = ChkAlpha(Value)
    print(Ret)

if __name__ == "__main__":
    main()
