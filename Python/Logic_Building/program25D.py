# 1. Accept number from user and display below pattern. 
# Input :  
# Row = 4
# Col = 5
# 1   2   3   4   5
# -1  -2  -3  -4  -5
# 1   2   3   4   5
# -1  -2  -3  -4  -5
# 1   2   3   4   5


def display(i,j):
    for x in range(1,i+1):
        for y in range(1,j+1):
            if(x % 2):
                print(-y,end="   ")

            else:
                print("",y,end="   ")
            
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
