def find_coins_greedy(amount):
    coins = [50, 25, 10, 5, 2, 1]
    result = {}
    for coin in coins:
        if amount >= coin:
            cnt = amount // coin
            amount -= cnt * coin
            result[coin] = cnt
    return result



def find_min_coins(amount):
    coins = [50, 25, 10, 5, 2, 1]
    max_value = amount + 1
    dp = [0] + [max_value] * amount
    last = [0] * (amount + 1)

    for coin in coins:
        for s in range(coin, amount + 1):
            if dp[s - coin] + 1 < dp[s]:
                dp[s] = dp[s - coin] + 1
                last[s] = coin

    result = {}
    s = amount
    while s > 0:
        c = last[s]
        result[c] = result.get(c, 0) + 1
        s -= c

    return result


if __name__ == "__main__":
    amount = 113

    greedy = find_coins_greedy(amount)
    dp = find_min_coins(amount)

    print("Greedy:", greedy)
    print("DP:", dp)
