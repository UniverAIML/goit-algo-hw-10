import matplotlib.pyplot as plt
import numpy as np
import scipy.integrate as spi
import random


def f(x):
    """Функція для інтегрування: f(x) = x^2"""
    return x ** 2


def monte_carlo_integration(func, a, b, num_samples=100000):
    """
    Обчислення інтеграла методом Монте-Карло
    
    Args:
        func: функція для інтегрування
        a: нижня межа
        b: верхня межа  
        num_samples: кількість випадкових точок
    
    Returns:
        tuple: (значення інтеграла, точки всередині, точки зовні)
    """
    # Знаходимо максимальне значення функції на інтервалі
    x_vals = np.linspace(a, b, 1000)
    y_max = max(func(x_vals))
    
    inside_points = []
    outside_points = []
    
    # Генеруємо випадкові точки
    for _ in range(num_samples):
        x = random.uniform(a, b)
        y = random.uniform(0, y_max)
        
        if y <= func(x):
            inside_points.append((x, y))
        else:
            outside_points.append((x, y))
    
    # Обчислюємо площу
    area_rectangle = (b - a) * y_max
    ratio = len(inside_points) / num_samples
    integral_value = area_rectangle * ratio
    
    return integral_value, inside_points, outside_points


def analytical_integration(a, b):
    """Аналітичне обчислення інтеграла x^2"""
    return (b**3 - a**3) / 3


def plot_monte_carlo_result(func, a, b, inside_points, outside_points):
    """Візуалізація результатів методу Монте-Карло"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    # Графік функції
    x = np.linspace(-0.5, 2.5, 400)
    y = func(x)
    
    ax1.plot(x, y, 'r', linewidth=2, label='f(x) = x²')
    
    # Область інтегрування
    ix = np.linspace(a, b, 100)
    iy = func(ix)
    ax1.fill_between(ix, iy, color='lightblue', alpha=0.5, label='Область інтегрування')
    
    ax1.axvline(x=a, color='gray', linestyle='--', alpha=0.7)
    ax1.axvline(x=b, color='gray', linestyle='--', alpha=0.7)
    ax1.set_xlim([x[0], x[-1]])
    ax1.set_ylim([0, max(y) + 0.1])
    ax1.set_xlabel('x')
    ax1.set_ylabel('f(x)')
    ax1.set_title(f'Графік f(x) = x² від {a} до {b}')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Точки Монте-Карло
    if inside_points:
        inside_x, inside_y = zip(*inside_points[:2000])  # Показуємо перші 2000 точок
        ax2.scatter(inside_x, inside_y, c='green', s=1, alpha=0.6, label='Точки всередині')
    
    if outside_points:
        outside_x, outside_y = zip(*outside_points[:2000])
        ax2.scatter(outside_x, outside_y, c='red', s=1, alpha=0.6, label='Точки зовні')
    
    ax2.plot(ix, iy, 'r', linewidth=2, label='f(x) = x²')
    ax2.set_xlim([a, b])
    ax2.set_ylim([0, func(b)])
    ax2.set_xlabel('x')
    ax2.set_ylabel('f(x)')
    ax2.set_title('Метод Монте-Карло')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()


def compare_methods():
    """Порівняння різних методів обчислення інтеграла"""
    a, b = 0, 2
    
    print("Обчислення інтеграла функції f(x) = x² від 0 до 2")
    print("=" * 60)
    
    # Аналітичний розрахунок
    analytical_result = analytical_integration(a, b)
    print(f"Аналітичний результат: {analytical_result:.10f}")
    
    # Scipy quad
    scipy_result, scipy_error = spi.quad(f, a, b)
    print(f"SciPy quad: {scipy_result:.10f} (похибка: {scipy_error:.2e})")
    
    # Монте-Карло з різною кількістю точок
    sample_sizes = [1000, 10000, 100000, 1000000]
    
    print(f"\nМетод Монте-Карло:")
    print(f"{'Точок':<10} {'Результат':<12} {'Похибка':<12} {'Відносна похибка %':<15}")
    print("-" * 60)
    
    for num_samples in sample_sizes:
        mc_result, _, _ = monte_carlo_integration(f, a, b, num_samples)
        error = abs(mc_result - analytical_result)
        relative_error = (error / analytical_result) * 100
        
        print(f"{num_samples:<10} {mc_result:<12.6f} {error:<12.6f} {relative_error:<15.3f}")
    
    return analytical_result, scipy_result


def main():
    a, b = 0, 2
    
    # Основне обчислення з візуалізацією
    print("Обчислення інтеграла методом Монте-Карло")
    print("Функція: f(x) = x²")
    print(f"Межі інтегрування: від {a} до {b}")
    print("-" * 50)
    
    # Монте-Карло з 100000 точок
    mc_result, inside_points, outside_points = monte_carlo_integration(f, a, b, 100000)
    
    print(f"Результат Монте-Карло (100000 точок): {mc_result:.6f}")
    print(f"Кількість точок всередині: {len(inside_points)}")
    print(f"Кількість точок зовні: {len(outside_points)}")
    
    # Показати графік
    plot_monte_carlo_result(f, a, b, inside_points, outside_points)
    
    # Порівняння методів
    print("\n" + "=" * 60)
    analytical_result, scipy_result = compare_methods()
    
    print(f"\nВисновки:")
    print(f"- Аналітичний результат: {analytical_result:.6f}")
    print(f"- Результат Монте-Карло: {mc_result:.6f}")
    print(f"- Абсолютна похибка: {abs(mc_result - analytical_result):.6f}")
    print(f"- Відносна похибка: {abs(mc_result - analytical_result)/analytical_result*100:.3f}%")


if __name__ == "__main__":
    main()