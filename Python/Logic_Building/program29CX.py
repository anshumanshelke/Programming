# Accept Character from user and check 
# whether it is digit or not (0-9). 
# Input :  7 
# Output :  TRUE 
# Input :  d 
# Output :  FALSE 
"""
 chr() func converts number to character
 ord() func convrts chr to no
"""

def ChkDig(ch):
    Flag = False

    if(len(ch) != 1):
        return("Please enter valid input")

    if(((ch) >= 0 and (ch) <= 9)):
        Flag = True

    return Flag

def main():
    Value = input("Enter Alphabet :")
    Ret = ChkDig(Value)
    print(Ret)

if __name__ == "__main__":
    main()
