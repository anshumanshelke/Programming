# 1. Accept number of rows and number of columns from user 
# and display below pattern.
# Input :  
# Row = 4  
# Col = 3 

# output = 
# *   *   *
# *   *   *
# *   *   *
# *   *   *


def display(i,j):
    for _ in range(0,i):
        for _ in range(0,j):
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
