# 1. Accept number from user and display below pattern. 
# Input :  
# Row = 4
# Col = 4
"""
1   2   3   4 
2   3   4   5   
3   4   5   6   
4   5   6   7
"""

def display(i,j):
    Cnt = 0
    for x in range(1,i+1):
        for y in range(1,j+1):
            print(Cnt+y,end = "     ")
            
        print("")
        Cnt += 1

    print("")

def main():
    Col = 0
    Row = 0

    Row = int(input("Enter required row : "))
    Col = int(input("Enter required column : "))

    display(Row,Col)


if __name__ == "__main__":
    main()
