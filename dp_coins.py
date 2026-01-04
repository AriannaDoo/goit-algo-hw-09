def find_min_coins(amount: int) -> dict:
    """
    Алгоритм динамічного програмування для знаходження
    мінімальної кількості монет.
    """

    coins = [50, 25, 10, 5, 2, 1]

    # dp[i] - мінімальна кількість монет для суми 
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    # prev[i] - монета, яка була використана останньою
    prev = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                prev[i] = coin

    # Відновлення набору монет
    result = {}
    current = amount
    while current > 0:
        coin = prev[current]
        result[coin] = result.get(coin, 0) + 1
        current -= coin

    return result
