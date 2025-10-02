import time
from typing import Dict, List


def find_coins_greedy(amount: int, coins: List[int] = [50, 25, 10, 5, 2, 1]) -> Dict[int, int]:
    """Жадібний алгоритм розміну монет"""
    if amount <= 0:
        return {}
    
    result = {}
    
    for coin in coins:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= coin * count
    
    return result


def find_min_coins(amount: int, coins: List[int] = [50, 25, 10, 5, 2, 1]) -> Dict[int, int]:
    """Алгоритм динамічного програмування для мінімальної кількості монет"""
    if amount <= 0:
        return {}
    
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    parent = [-1] * (amount + 1)
    
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                parent[i] = coin
    
    if dp[amount] == float('inf'):
        return {}
    
    result = {}
    current = amount
    
    while current > 0:
        coin = parent[current]
        result[coin] = result.get(coin, 0) + 1
        current -= coin
    
    return result


def compare_algorithms(amounts: List[int] = [113, 1000, 5000, 10000]) -> None:
    """Порівняння ефективності алгоритмів"""
    print("Порівняння алгоритмів розміну монет")
    print("=" * 50)
    
    for amount in amounts:
        print(f"\nСума: {amount}")
        print("-" * 25)
        
        start_time = time.time()
        greedy_result = find_coins_greedy(amount)
        greedy_time = time.time() - start_time
        greedy_total = sum(greedy_result.values())
        
        start_time = time.time()
        dp_result = find_min_coins(amount)
        dp_time = time.time() - start_time
        dp_total = sum(dp_result.values())
        
        print(f"Жадібний: {greedy_result} ({greedy_total} монет, {greedy_time:.6f} сек)")
        print(f"ДП: {dp_result} ({dp_total} монет, {dp_time:.6f} сек)")
        print(f"Жадібний швидше у {dp_time / greedy_time:.1f} разів")


if __name__ == "__main__":
    test_amount = 113
    
    print(f"Розмін суми {test_amount}:")
    print("=" * 30)
    
    greedy_result = find_coins_greedy(test_amount)
    dp_result = find_min_coins(test_amount)
    
    print(f"Жадібний алгоритм: {greedy_result}")
    print(f"Кількість монет: {sum(greedy_result.values())}")
    
    print(f"Динамічне програмування: {dp_result}")
    print(f"Кількість монет: {sum(dp_result.values())}")
    
    print("\n" + "=" * 50)
    compare_algorithms()