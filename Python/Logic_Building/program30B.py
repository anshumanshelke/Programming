# 2. Accept character from user. If character is small Convert its
# corresponding capital character, and if it small then Convert its
# corresponding capital. In other cases Convert as it is.
# Input : Q
# Output : q
# Input : m
# Output : M
# Input : 4
# Output : 4
# Input : %
# Output : %

"""
using {:d} is known as using format specifier in python
 chr() func converts number to character
 ord() func convrts chr to no
"""


def Convert(RawVal):
    val = ord(RawVal) 
    if (val >= 97 and val <= (97+26)):
        val = val - 32
    elif(val >= 65 and val <= (65+26)):
        val = val + 32
    else:
        FinalVal = RawVal

    FinalVal = chr(val)
    return FinalVal

def main():
    InputVal = input("Enter character : ")

    if(len(InputVal) != 1):
        print("Incorrect Input, please enter only one character")

    else:
        print(Convert(InputVal))
    

if __name__ == "__main__":
    main()