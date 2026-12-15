def main():
    import sys
    input = sys.stdin.readline

    N, K = map(int, input().split())
    attackedXY = [0] * N
    attackedXZ = [0] * N
    attackedYZ = [0] * N
    full_mask = (1 << N) - 1

    for _ in range(K):
        x, y, z = map(int, input().split())
        x -= 1; y -= 1; z -= 1
        attackedXY[x] |= 1 << y
        attackedXZ[x] |= 1 << z
        attackedYZ[y] |= 1 << z

    for x in range(N):
        row_mask = attackedXY[x]
        if row_mask != full_mask:
            missing_y_mask = (~row_mask) & full_mask
            y_bit = missing_y_mask & -missing_y_mask
            # iterate all missing y bits
            while missing_y_mask:
                y_bit = missing_y_mask & -missing_y_mask
                y = (y_bit.bit_length() - 1)
                missing_y_mask ^= y_bit
                free_z = (~attackedXZ[x]) & (~attackedYZ[y]) & full_mask
                if free_z:
                    z_bit = free_z & -free_z
                    z = (z_bit.bit_length() - 1)
                    print("NO")
                    print(x + 1, y + 1, z + 1)
                    return

    print("YES")

if __name__ == "__main__":
    main()