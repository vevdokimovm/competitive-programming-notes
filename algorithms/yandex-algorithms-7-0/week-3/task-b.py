def main():
    import sys
    input = sys.stdin.readline

    n = int(input())
    a = [0] * n
    # Для экономии памяти стримим по строка
    for i in range(n):
        row = list(map(int, input().split()))
        v = 0
        for j in range(n):
            if i != j:
                v |= row[j]
        a[i] = v

    print(" ".join(map(str, a)))


if __name__ == "__main__":
    main()