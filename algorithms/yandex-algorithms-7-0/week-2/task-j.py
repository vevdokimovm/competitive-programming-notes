import sys
sys.setrecursionlimit(10**7)
input = sys.stdin.readline

# Вспомогательные функции для 61-битного умножения
def modmul(a, b, mod):
    c = a * b
    c = (c >> 61) + (c & mod)
    if c >= mod:
        c -= mod
    return c


def modadd(a, b, mod):
    c = a + b
    if c >= mod:
        c -= mod
    return c


class SegmentTree:
    # Убрали __slots__, чтобы не забывать поля
    def __init__(self, A):
        self.n = len(A)
        # размер = степень двойки >= n
        size = 1
        while size < self.n:
            size <<= 1
        self.size = size
        N2 = size * 2

        self.h1 = [0] * N2
        self.h2 = [0] * N2
        self.lzf = [False] * N2
        self.lzv = [0] * N2

        # параметры хеширования
        self.MOD1 = (1 << 61) - 1
        self.MOD2 = (1 << 61) - 1
        self.BASE1 = 91138233
        self.BASE2 = 97266353

        # предвычисляем степени баз и их суммы
        self.pow1 = [1] * (size + 1)
        self.pow2 = [1] * (size + 1)
        for i in range(1 ,size + 1):
            self.pow1[i] = modmul(self.pow1[i-1], self.BASE1, self.MOD1)
            self.pow2[i] = modmul(self.pow2[i-1], self.BASE2, self.MOD2)

        self.sum1 = [0] * (size + 1)
        self.sum2 = [0] * (size + 1)
        s1 = s2 = 0
        for i in range(size):
            s1 = modadd(s1, self.pow1[i], self.MOD1)
            s2 = modadd(s2, self.pow2[i], self.MOD2)
            self.sum1[i+1] = s1
            self.sum2[i+1] = s2

        # строим листья
        for i in range(self.n):
            self.h1[size+i] = A[i] % self.MOD1
            self.h2[size+i] = A[i] % self.MOD2
        # и внутренние
        for idx in range(size-1, 0, -1):
            self._pull(idx)


def _pull(self, idx):
    l = idx<<1
    r = l|1
    # вычисляем длину правого ребенка по "уровню" в дереве
    # проще: правый ребенок покрывает ту же длину, что и левый
    seg_len = self.size >> (idx.bit_length() - 1)
    # но безопасней взять половину от длины текущего
    half = seg_len // 2
    self.h1[idx] = modadd(
        modmul(self.h1[l], self.pow1[half], self.MOD1),
        self.h1[r], self.MOD1
    )
    self.h2[idx] = modadd(
        modmul(self.h2[l], self.pow2[half], self.MOD2),
        self.h2[r], self.MOD2
    )


def _apply(self, idx, seg_len, v):
    self.lzf[idx] = True
    self.lzv[idx] = v
    self.h1[idx] = modmul(v, self.sum1[seg_len], self.MOD1)
    self.h2[idx] = modmul(v, self.sum2[seg_len], self.MOD2)


def _push(self, idx, seg_len):
    if not self.lzf[idx]:
        return
    l = idx << 1
    r = l | 1
    half = seg_len // 2
    self._apply(l, half, self.lzv[idx])
    self._apply(r, half, self.lzv[idx])
    self.lzf[idx] = False


def update(self, idx, seg_l, seg_r, ql, qr, v):
    if ql <= seg_l and seg_r <= qr:
        self._apply(idx, seg_r - seg_l + 1, v)
        return
    if seg_r < ql or qr < seg_l:
        return
    self._push(idx, seg_r - seg-l + 1)
    mid = (seg_l + seg_r) // 2
    self.update(idx << 1,         seg_l, mid, ql, qr, v)
    self.update(idx << 1 | 1, mid + 1, seg_r, ql, qr, v)
    self._pull(idx)


def query(self, idx, seg_l, seg_r, ql, qr):
    if ql <= seg_l and seg_r <= qr:
        return self.h1[idx], self.h2[idx], seg_r - seg_l + 1
    if seg_r < ql or qr < seg_l:
        return 0, 0, 0
    self._push(idx, seg_r - seg_l + 1)
    mid = (seg_l + seg_r) // 2
    h1a, h2a, n1 = self.query(idx << 1,         seg_l, mid, ql, qr)
    h1b, h2b, n2 = self.query(idx << 1 | 1, mid + 1, seg_r, ql, qr)
    h1 = modadd(modmul(h1a, self.pow1[n2], self.MOD1), h1b, self.MOD1)
    h2 = modadd(modmul(h2a, self.pow2[n2], self.MOD2), h2b, self.MOD2)
    return h1, h2, n1 + n2


def solve():
    n = int(input())
    A = list(map(int, input().split()))
    Q = int(input())
    st = segmentTree(A)

    res = []
    for _ in range(Q):
        t, L, R, K = map(int, input().split())
        L -= 1; R -= 1
        if t == 0:
            st.update(1, 0, st.size - 1, L, R, K)
        else:
            h1a, h2a, _ = st.query(1, 0, st.size - 1, L, L + K - 1)
            h1b, h2b, _ = st.query(1, 0, st.size - 1, R, R + K - 1)
            res.append('+' if (h1a, h2a) == (h1b, h2b) else '-')
    print(''.join(res))


if __name__ == '__main__':
    solve()
