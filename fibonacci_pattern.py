"""
Fibonacci Pattern Window Sum Analysis
Starting value: Fibonacci numbers
Pattern explores windows starting at Fibonacci sequence values
"""

import matplotlib.pyplot as plt
from typing import Tuple, List


def fibonacci(n: int) -> int:
    """Generate the nth Fibonacci number (1-indexed)."""
    if n <= 0:
        return 0
    if n == 1:
        return 1
    a, b = 1, 1
    for _ in range(n - 2):
        a, b = b, a + b
    return b


def fibonacci_windowsum(k: int, windowlength: int) -> Tuple[List[int], float, float, float, float]:
    """
    Generate a window of consecutive integers with FIBONACCI starting pattern.
    
    Args:
        k: Starting value for the range (k = fibonacci(i))
        windowlength: Length of the window (windowlength = i)
        
    Returns:
        Tuple containing (window_list, total_sum, average, ratio_to_fib, growth_factor)
    """
    if k <= 0 or windowlength < 0:
        return [], 0, 0, 0, 0

    result = list(range(k, k + windowlength + 1))
    total_sum = sum(result)
    average = total_sum / len(result) if result else 0
    
    # Ratio between sum and starting fibonacci number
    ratio_to_fib = total_sum / k if k > 0 else 0
    
    # Growth factor from previous iteration
    growth_factor = 0
    
    return result, total_sum, average, ratio_to_fib, growth_factor


def analyze_fibonacci_pattern(iterations: int = 9):
    """Analyze and print Fibonacci pattern results."""
    results_data = []
    fib_values = [fibonacci(i) for i in range(1, iterations + 1)]
    
    print("\n" + "="*130)
    print(f"{'FIBONACCI PATTERN WINDOW SUM ANALYSIS (k=fib(i), windowlength=i)'.center(130)}")
    print("="*130 + "\n")
    
    print(f"{'Iter':^6} | {'Fib(i)':^12} | {'Window Len':^12} | {'Window List (first 5 & last)':^35} | {'Total Sum':^12} | {'Average':^12} | {'Sum/Fib(i)':^12}")
    print("-"*130)
    
    fib_growth = []
    prev_fib = 0
    
    for i in range(1, iterations + 1):
        k = fibonacci(i)
        windowlength = i
        window_list, total_sum, average, ratio_to_fib, _ = fibonacci_windowsum(k, windowlength)
        
        # Format window list for display (show first 5 and last element)
        if len(window_list) <= 5:
            window_str = str(window_list)
        else:
            window_str = str(window_list[:5]) + "..." + str([window_list[-1]])
        window_str = window_str[:35]
        
        # Fibonacci growth ratio
        fib_ratio = k / prev_fib if prev_fib > 0 else 0
        fib_growth.append(fib_ratio)
        prev_fib = k
        
        print(f"{i:^6} | {k:^12} | {windowlength:^12} | {window_str:^35} | {total_sum:^12.0f} | {average:^12.2f} | {ratio_to_fib:^12.2f}")
        
        results_data.append({
            'iteration': i,
            'fibonacci_value': k,
            'window_length': windowlength,
            'window_list': window_list,
            'total_sum': total_sum,
            'average': average,
            'ratio_to_fib': ratio_to_fib,
            'fib_growth_ratio': fib_ratio,
            'window_count': len(window_list)
        })
    
    print("="*130 + "\n")
    
    # Mathematical analysis
    print("📊 MATHEMATICAL PROPERTIES DISCOVERED:\n")
    print("1. FIBONACCI SEQUENCE (golden ratio convergence)")
    for d in results_data[:6]:
        i = d['iteration']
        fib = d['fibonacci_value']
        ratio = d['fib_growth_ratio']
        phi = 1.618
        print(f"   i={i}: Fib({i})={fib:>4} | Growth Ratio={ratio:>6.4f} (converges to φ≈{phi})")
    
    print("\n2. WINDOW PROPERTIES")
    for d in results_data[:5]:
        i = d['iteration']
        fib_start = d['fibonacci_value']
        win_len = d['window_length']
        count = d['window_count']
        print(f"   i={i}: Starting at Fib({i})={fib_start}, window length=i={win_len}, covering {count} integers")
    
    print("\n3. AVERAGE TO STARTING VALUE RATIO")
    for d in results_data[:5]:
        i = d['iteration']
        avg = d['average']
        fib_start = d['fibonacci_value']
        ratio = d['ratio_to_fib']
        print(f"   i={i}: average={avg:.2f}, Fib({i})={fib_start}, ratio(sum/Fib)={ratio:.2f}")
    
    print()
    return results_data


def plot_fibonacci_analysis(results_data: List[dict]):
    """Create visualizations for Fibonacci pattern."""
    iterations = [d['iteration'] for d in results_data]
    fib_values = [d['fibonacci_value'] for d in results_data]
    totals = [d['total_sum'] for d in results_data]
    averages = [d['average'] for d in results_data]
    ratios = [d['ratio_to_fib'] for d in results_data]
    window_sizes = [d['window_count'] for d in results_data]
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Fibonacci Pattern Window Sum Analysis (k=Fib(i), windowlength=i)', fontsize=16, fontweight='bold')
    
    # Plot 1: Fibonacci Starting Values
    axes[0, 0].plot(iterations, fib_values, marker='o', linewidth=2, markersize=8, color='#ff7f0e')
    axes[0, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 0].set_ylabel('Fibonacci Value', fontsize=11, fontweight='bold')
    axes[0, 0].set_title('Starting Values: Fibonacci Sequence', fontsize=12, fontweight='bold')
    axes[0, 0].grid(True, alpha=0.3)
    
    # Plot 2: Total Sum Growth
    axes[0, 1].plot(iterations, totals, marker='o', linewidth=2, markersize=8, color='#d62728')
    axes[0, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 1].set_ylabel('Total Sum', fontsize=11, fontweight='bold')
    axes[0, 1].set_title('Total Sum Growth (Fibonacci Accelerated)', fontsize=12, fontweight='bold')
    axes[0, 1].grid(True, alpha=0.3)
    
    # Plot 3: Ratio of Sum to Starting Fibonacci
    axes[1, 0].plot(iterations, ratios, marker='^', linewidth=2, markersize=8, color='#2ca02c')
    axes[1, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 0].set_ylabel('Sum / Fib(i)', fontsize=11, fontweight='bold')
    axes[1, 0].set_title('How Many Times Larger is Sum vs Starting Fib Number', fontsize=12, fontweight='bold')
    axes[1, 0].grid(True, alpha=0.3)
    
    # Plot 4: Window Size = i
    axes[1, 1].plot(iterations, window_sizes, marker='D', linewidth=2, markersize=8, color='#1f77b4', label='Actual Window Size')
    axes[1, 1].plot(iterations, iterations, marker='s', linewidth=2, markersize=8, color='#9467bd', linestyle='--', label='Expected (windowlength=i)')
    axes[1, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 1].set_ylabel('Window Size', fontsize=11, fontweight='bold')
    axes[1, 1].set_title('Window Size = i + 1 Elements', fontsize=12, fontweight='bold')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('fibonacci_pattern_analysis.png', dpi=300, bbox_inches='tight')
    print("📊 Graph saved as 'fibonacci_pattern_analysis.png'\n")
    plt.show()


if __name__ == "__main__":
    results_data = analyze_fibonacci_pattern(iterations=9)
    plot_fibonacci_analysis(results_data)
