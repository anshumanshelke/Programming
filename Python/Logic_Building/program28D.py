# 1. Accept number from user and display below pattern. 
# Input :  
# Row = 5
# Col = 5
"""
*   *   *   *   *   *
*   #   #   #   *   *
*   #   #   *   $   *
*   #   *   $   $   *
*   *   $   $   $   *
*   *   *   *   *   *

"""

def display(i,j):
    for x in range(i,0,-1):
        for y in range(1,j+1):
            if(x == y or x == 1 or y == 1 or x == i or y == j):
                print("*    ",end = "")
            elif(y > x):
                print("$    ",end="")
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
