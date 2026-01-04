def find_coins_greedy(amount: int) -> dict:
    """
    Жадібний алгоритм видачі решти.
    На кожному кроці обирається найбільший доступний номінал.
    """

    coins = [50, 25, 10, 5, 2, 1]
    result = {}

    for coin in coins:
        count = amount // coin
        if count > 0:
            result[coin] = count
            amount -= coin * count

    return result
