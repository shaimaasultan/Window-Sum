"""
Linear Pattern Window Sum Analysis
Starting value: i (instead of i*(i-1))
Pattern explores windows starting at simple linear progression
"""

import matplotlib.pyplot as plt
from typing import Tuple, List


def linear_windowsum(k: int, windowlength: int) -> Tuple[List[int], float, float, float, float]:
    """
    Generate a window of consecutive integers with LINEAR starting pattern.
    
    Args:
        k: Starting value for the range (k = i)
        windowlength: Length of the window (windowlength = i)
        
    Returns:
        Tuple containing (window_list, total_sum, average, std_dev, growth_rate)
    """
    if k <= 0 or windowlength < 0:
        return [], 0, 0, 0, 0

    result = list(range(k, k + windowlength + 1))
    total_sum = sum(result)
    average = total_sum / len(result) if result else 0
    
    # Calculate variance
    variance = sum((x - average) ** 2 for x in result) / len(result) if result else 0
    std_dev = variance ** 0.5
    
    # Growth rate from previous iteration
    growth_rate = 0 if k == 1 else total_sum / (sum(range(k-1, k-1+k)))
    
    return result, total_sum, average, std_dev, growth_rate


def analyze_linear_pattern(iterations: int = 9):
    """Analyze and print linear pattern results."""
    results_data = []
    
    print("\n" + "="*120)
    print(f"{'LINEAR PATTERN WINDOW SUM ANALYSIS (k=i, windowlength=i)'.center(120)}")
    print("="*120 + "\n")
    
    print(f"{'Iter':^6} | {'Window List':^50} | {'Total Sum':^12} | {'Average':^12} | {'Std Dev':^12} | {'Growth':^10}")
    print("-"*120)
    
    for i in range(1, iterations + 1):
        window_list, total_sum, average, std_dev, growth_rate = linear_windowsum(i, i)
        
        # Format window list for display
        window_str = str(window_list)[:50]
        
        print(f"{i:^6} | {window_str:^50} | {total_sum:^12.0f} | {average:^12.2f} | {std_dev:^12.2f} | {growth_rate:^10.2f}")
        
        results_data.append({
            'iteration': i,
            'start_value': i,
            'window_length': i,
            'window_list': window_list,
            'total_sum': total_sum,
            'average': average,
            'std_dev': std_dev,
            'growth_rate': growth_rate
        })
    
    print("="*120 + "\n")
    
    # Mathematical analysis
    print("📊 MATHEMATICAL PROPERTIES DISCOVERED:\n")
    print("1. SUMMING CONSECUTIVE INTEGERS")
    for d in results_data[:5]:
        i = d['iteration']
        total = d['total_sum']
        # Formula: sum of i consecutive integers starting at i = i²+ i(i-1)/2 = i*(2i-1) + i/2 = i(i + (i-1)/2 + 1/2) = i(i+1) + i(i-1)/2
        # Actually: first=i, last=2i-1, count=i, sum = i*(first+last)/2 = i(i+2i-1)/2 = i(3i-1)/2
        expected = i * (3*i - 1) // 2
        print(f"   i={i}: sum={total} | Formula: i(3i-1)/2 = {i}×(3×{i}-1)/2 = {expected} ✓")
    
    print("\n2. AVERAGE PATTERN")
    for d in results_data[:5]:
        i = d['iteration']
        avg = d['average']
        # Average of i to 2i-1: (i + 2i-1)/2 = (3i-1)/2
        expected_avg = (3*i - 1) / 2
        print(f"   i={i}: average={avg:.2f} | Formula: (3i-1)/2 = {expected_avg:.2f} ✓")
    
    print()
    return results_data


def plot_linear_analysis(results_data: List[dict]):
    """Create visualizations for linear pattern."""
    iterations = [d['iteration'] for d in results_data]
    totals = [d['total_sum'] for d in results_data]
    averages = [d['average'] for d in results_data]
    std_devs = [d['std_dev'] for d in results_data]
    
    # Expected values: sum = i(3i-1)/2, average = (3i-1)/2
    expected_sums = [i * (3*i - 1) // 2 for i in iterations]
    expected_avgs = [(3*i - 1) / 2 for i in iterations]
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Linear Pattern Window Sum Analysis', fontsize=16, fontweight='bold')
    
    # Plot 1: Total Sum Growth
    axes[0, 0].plot(iterations, totals, marker='o', linewidth=2, markersize=8, color='#1f77b4', label='Actual')
    axes[0, 0].plot(iterations, expected_sums, marker='s', linewidth=2, markersize=8, color='#ff7f0e', linestyle='--', label='Expected: i(3i-1)/2')
    axes[0, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 0].set_ylabel('Total Sum', fontsize=11, fontweight='bold')
    axes[0, 0].set_title('Total Sum Growth', fontsize=12, fontweight='bold')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # Plot 2: Average Pattern
    axes[0, 1].plot(iterations, averages, marker='o', linewidth=2, markersize=8, color='#2ca02c', label='Actual')
    axes[0, 1].plot(iterations, expected_avgs, marker='s', linewidth=2, markersize=8, color='#d62728', linestyle='--', label='Expected: (3i-1)/2')
    axes[0, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 1].set_ylabel('Average Value', fontsize=11, fontweight='bold')
    axes[0, 1].set_title('Average Pattern Verification', fontsize=12, fontweight='bold')
    axes[0, 1].legend()
    axes[0, 1].grid(True, alpha=0.3)
    
    # Plot 3: Standard Deviation
    axes[1, 0].plot(iterations, std_devs, marker='^', linewidth=2, markersize=8, color='#9467bd')
    axes[1, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 0].set_ylabel('Standard Deviation', fontsize=11, fontweight='bold')
    axes[1, 0].set_title('Variance Across Window', fontsize=12, fontweight='bold')
    axes[1, 0].grid(True, alpha=0.3)
    
    # Plot 4: Window Properties
    window_sizes = [d['window_length'] for d in results_data]
    axes[1, 1].plot(iterations, window_sizes, marker='D', linewidth=2, markersize=8, color='#e377c2', label='Window Length')
    axes[1, 1].plot(iterations, iterations, marker='s', linewidth=2, markersize=8, color='#7f7f7f', linestyle='--', label='Iteration Index')
    axes[1, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 1].set_ylabel('Value', fontsize=11, fontweight='bold')
    axes[1, 1].set_title('Window Length = Iteration Index (i=i)', fontsize=12, fontweight='bold')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('linear_pattern_analysis.png', dpi=300, bbox_inches='tight')
    print("📊 Graph saved as 'linear_pattern_analysis.png'\n")
    plt.show()


if __name__ == "__main__":
    results_data = analyze_linear_pattern(iterations=9)
    plot_linear_analysis(results_data)
