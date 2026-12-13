# 1. Accept number from user and display below pattern. 
# Input :  
# Row = 7
# Col = 4 
"""
1   2   3   4   
5   6   7   8   
9   1   2   3
4   5   6   7
"""

def display(i,j):
    cnt = 1
    for x in range(i,0,-1):
        for y in range(j,0,-1):
                print(cnt,end="   ")
                cnt += 1
                if(cnt == 10):
                     cnt = 1
                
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
