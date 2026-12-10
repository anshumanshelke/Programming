# * 2. Accept number from user and display
# * below pattern.
# * Input :  5
# * Output :  1   *   2   *   3   *   4   *   5   *

def display(N):
    for i in range(1,(N+1)):
        print(i,"   *   ",end = "")


def main():
    N = 0

    N = int(input("Enter frequency : "))

    display(N)


if __name__ == "__main__":
    main()
