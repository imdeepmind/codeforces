import sys


def solution():
    input = int(sys.stdin.read().strip())

    if input % 2 == 0 and input > 2:
        print("YES")
    else:
        print("NO")


if __name__ == "__main__":
    solution()
