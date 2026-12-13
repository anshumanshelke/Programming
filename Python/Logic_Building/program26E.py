# 1. Accept number from user and display below pattern. 
# Input :  
# Row = 6
# Col = 6
"""
1   2   3   4
1   *   *   4
1   *   *   4
1   2   3   4
"""

def display(i,j):
    for x in range(1,i+1):
        Cnt = 1
        for y in range(1,j+1,1):
            
            if(x == 1 or y==1 or x == i or y == j):
                print(Cnt,end = "   ")
                Cnt += 1
            else:
                print("*   ",end="")
        print("")

def main():
    Col = 0
    Row = 0

    Row = int(input("Enter required row : "))
    Col = int(input("Enter required column : "))

    display(Row,Col)


if __name__ == "__main__":
    main()
