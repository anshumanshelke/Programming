# 4. Accept Character from user and 
# check whether it is special symbol
# or not (!, @, #, $, %, ^, &, *).
# Input : %
# Output : TRUE
# Input : d
# Output : FALSE

# [33-47] Ascii values for the special symbol 

"""
using {:d} is known as using format specifier in python
 chr() func ChkSymbols number to character
 ord() func convrts chr to no
"""

def ChkSymbol(RawVal):
    Flag = False
    val = ord(RawVal) 
    if ((val >= 33 and val <= 47) or
        (val >= 58 and val <= 64) or
        (val >= 91 and val <= 96) or
        (val >= 123 and val <= 127)):  #Checking for Lower Case letter
        Flag = True

    return Flag

def main():
    InputVal = input("Enter character : ")

    if(len(InputVal) != 1):
        print("Incorrect Input, please enter only one character")

    else:
        print(ChkSymbol(InputVal))
    
if __name__ == "__main__":
    main()