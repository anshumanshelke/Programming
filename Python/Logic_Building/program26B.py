# 1. Accept number from user and display below pattern. 
# Input :  
# Row = 4
# Col = 4
"""
            y
        1   2   3   4   
    4    *   *   *   *
x   3    *   *   *   #
    2    *   *   #   #
    1    *   #   #   #

"""

def display(i,j):
    for x in range(i,0,-1):
        for y in range(1,j+1,1):
            if(x >= y):
                print("*    ",end = "")
            else:
                print("#    ",end="")
        print("")

def main():
    Col = 0
    Row = 0

    Row = int(input("Enter required row : "))
    Col = int(input("Enter required column : "))

    display(Row,Col)


if __name__ == "__main__":
    main()
