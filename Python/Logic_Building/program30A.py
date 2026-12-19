# 1. Write a program which displays ASCII table. Table contains symbol,
# Decimal, Hexadecimal and Octal representation of every member from
# 0 to 255.
# void DisplayASCII()
# {
# // Logic
# }
# int main()
# {
# DisplayASCII();
# return 0;
# }

"""
using {:d} is known as using format specifier in python
 chr() func converts number to character
 () func convrts chr to no
"""


def Display():
    print("Decimal",end = " ")
    print("Octal",end = " ")
    print("Char",end = " ")
    print("Hexadeciaml",)

    for i in range(0,256):
        print(f"{i:d}",end="        ") #decimal
        print(f"{i:X}",end="        ") #Hex
        print(chr(i),end="        ") #octal
        # print(f"{i:X}",end=" ") #hexadeciaml
        print(f"{i:X}")         #hexadeciaml

    print()

def main():
    Display()

if __name__ == "__main__":
    main()