# 1. Accept number of rows and number of columns from user 
# and display below pattern.
# Input :  
# Row = 3
# Col = 4

"""
 output = 
*   #   *   #
*   #   *   #
*   #   *   #
"""

def display(i,j):
    for x in range(1,i+1):
        for y in range(j,0,-1):

            if(y % 2):
                print("#    ",end="")

            else:
                print("*    ",end="")

        print("")

    print("")

def main():
    Col = 0
    Row = 0

    Row = int(input("Enter required row : "))
    Col = int(input("Enter required column : "))

    display(Row,Col)


if __name__ == "__main__":
    main()
