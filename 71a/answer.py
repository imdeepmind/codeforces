import sys


def solution():
    input = sys.stdin.read().strip().split("\n")
    words = input[1:]

    for word in words:
        if len(word) <= 10:
            print(word)
        else:
            first, last = word[0], word[-1]
            middle = len(word) - 2

            print(f"{first}{middle}{last}")


if __name__ == "__main__":
    solution()
