def main():
    n = int(input().strip())
    a = list(map(int, input().split()))
    # 1) Длина битовых представлений
    L = max(a).bit_length() if any(a) else 1

    # 2) Собираем все «единичные» индексы
    queue = []
    total = 0
    for i, v in enumerate(a):
        pc = v.bit_count()
        total += pc
        queue.extend([i] * pc)

    # 3) Если нечётно — невозможно
    if total & 1:
        print("impossible")
        return

    # 4) Формируем b, разбивая очередь попарно
    b = [0] * n
    half_pairs = total // 2
    for k in range(half_pairs):
        i1 = queue[2*k]
        i2 = queue[2*k+1]
        pos = k % L
        bit = 1 << pos
        b[i1] |= bit
        b[i2] |= bit

    # 5) Вывод
    print(*b)

if __name__ == "__main__":
    main()
