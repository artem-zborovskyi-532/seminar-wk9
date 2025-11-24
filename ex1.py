# Problem 1: Can I have some change, please!
    # Design an algorithm finding the minimum number of coins 𝑛 that add up to a given amount of
    # money 𝑀. For simplicity, we assume we have an infinite number of coins of each denomination
    # (£2, £1, 50p, 20p, 10p, 5p, 2p, 1p). You could use brute force to solve the problem, but there
    # is a better alternative that you probably used yourself in your everyday shopping.
    # Does this algorithm work if you do not have an infinite number of coins? For example, using
    # the coins you have in a till?

COINS = [200, 100, 50, 20, 10, 5, 2, 1]

# Brute force with memoization:

def find_change(amount:float) -> int:
    def min_ignore_none(a, b):
        if a is None:
            return b
        if b is None:
            return a
        return min(a, b)

    memo = {}
    memo[0] = 0

    truncated = int(amount * 100) / 100
    amount_coins = int(truncated * 100)

    for i in range(1, amount_coins + 1):
        for coin in COINS:
            subproblem = i - coin
            if subproblem < 0:
                continue
            memo[i] = min_ignore_none(memo.get(i), memo.get(subproblem) + 1)

    return memo[amount_coins]


# Greedy algorithm:

def find_min_coins(amount: float) -> int:
    amount_coins = int(round(amount * 100))
    count = 0
    
    for coin in COINS:
        count += amount_coins // coin
        amount_coins %= coin
    
    return count