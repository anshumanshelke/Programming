# 1. Accept number from user and display below pattern. 
# Input :  
# Row = 4
# Col = 4 
# 4   4   4   4   4
# 3   3   3   3   3
# 2   2   2   2   2
# 1   1   1   1   1


def display(i,j):
    for x in range(i,0,-1):
        for y in range(j,0,-1):
                print(x,end="   ")
            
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
