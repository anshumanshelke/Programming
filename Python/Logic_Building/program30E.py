# 5. Accept character from user and display its ASCII value in decimal,
# octal and hexadecimal format.
# Input : A
# Output : Decimal 65
# Octal 0101
# Hexadecimal 0X41

"""
using {:d} is known as using format specifier in python
 chr() func Displays number to character
 ord() func convrts chr to no
"""

def Display(RawVal):
    val = ord(RawVal) 
    print("Decimal : ",val)
    print(f"Octal : 0{val:o}")
    print(f"Hexadeciaml : 0X{val:X}")


def main():
    InputVal = input("Enter character : ")

    if(len(InputVal) != 1):
        print("Incorrect Input, please enter only one character")

    else:
        (Display(InputVal))
    
if __name__ == "__main__":
    main()