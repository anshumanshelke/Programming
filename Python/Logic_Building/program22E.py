# * 2. Accept number from user and display
# * below pattern.
# * Input :  4
# * Output :  # 1 * # 2 * # 3 * # 4 * 

def display(N):
    for i in range(2,((N*2)+1),2):
        print(i,end = " ")


def main():
    N = 0

    N = int(input("Enter frequency : "))

    display(N)


if __name__ == "__main__":
    main()
