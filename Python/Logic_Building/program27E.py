# 1. Accept number from user and display below pattern. 
# Input :  
# Row = 5
# Col = 5
"""
1   2   3   4
    2   3   4
        3   4
            4
"""

def display(i,j):
    for x in range(1,i+1):
        for y in range(1,j+1):
            if(y >= x):
                print(y,"   ",end = "")
            else:
                print("     ",end="")
        print("")

def main():
    Col = 0
    Row = 0

    Row = int(input("Enter required row : "))
    Col = int(input("Enter required column : "))

    display(Row,Col)


if __name__ == "__main__":
    main()
