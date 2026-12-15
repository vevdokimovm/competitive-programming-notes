MOD = 10**9 + 7

def numberOfWays(n: int, x: int) -> int:
	dp = [0] * (n + 1)
	dp[0] = 1

	i = 1
	while i ** x <= n:
		for j in range(n, i ** x - 1, -1):
			dp[j] = (dp[j] + dp[j - 1 ** x]) % MOD
		i += 1

	return dp[n]


n, x = [int(i) for i in input().split()]

print("n = ", n)
print("x = ", x)
print(numberOfWays(n, x))