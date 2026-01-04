from greedy_coins import find_coins_greedy
from dp_coins import find_min_coins

if __name__ == "__main__":
    amount = 113

    greedy_result = find_coins_greedy(amount)
    dp_result = find_min_coins(amount)

    print("Сума:", amount)
    print("Жадібний алгоритм:", greedy_result)
    print("Динамічне програмування:", dp_result)
