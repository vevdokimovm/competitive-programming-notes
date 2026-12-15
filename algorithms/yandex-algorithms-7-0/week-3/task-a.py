def main():
    x = int(input().strip())
    count = 0
    while x:
        x &= x - 1
        count += 1
    print(count)

if __name__ == "__main__":
    main()