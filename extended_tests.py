from coin_change import find_coins_greedy, find_min_coins
import time


def test_non_canonical_coins():
    print("Тест неканонічної системи монет [4, 3, 1]")
    print("=" * 40)
    
    non_canonical_coins = [4, 3, 1]
    test_amount = 6
    
    print(f"Розмін суми {test_amount} монетами {non_canonical_coins}:")
    
    greedy_result = find_coins_greedy(test_amount, non_canonical_coins)
    greedy_total = sum(greedy_result.values())
    
    dp_result = find_min_coins(test_amount, non_canonical_coins)
    dp_total = sum(dp_result.values())
    
    print(f"Жадібний: {greedy_result} ({greedy_total} монет)")
    print(f"ДП: {dp_result} ({dp_total} монет)")
    
    if greedy_total != dp_total:
        print("Жадібний алгоритм дає неоптимальний результат!")
    else:
        print("Обидва алгоритми дають однаковий результат")


def test_edge_cases():
    print("\nГраничні випадки")
    print("=" * 40)
    
    test_cases = [0, 1, 2, 49, 51]
    
    for amount in test_cases:
        print(f"\nСума: {amount}")
        print("-" * 15)
        
        greedy_result = find_coins_greedy(amount)
        dp_result = find_min_coins(amount)
        
        print(f"Жадібний: {greedy_result}")
        print(f"ДП: {dp_result}")


if __name__ == "__main__":
    test_non_canonical_coins()
    test_edge_cases()