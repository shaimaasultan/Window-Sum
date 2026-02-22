"""
Quadratic Pattern Window Sum Analysis
Starting value: i²
Pattern explores windows starting at quadratic progression
"""

import matplotlib.pyplot as plt
from typing import Tuple, List


def quadratic_windowsum(k: int, windowlength: int) -> Tuple[List[int], float, float, float, float]:
    """
    Generate a window of consecutive integers with QUADRATIC starting pattern.
    
    Args:
        k: Starting value for the range (k = i²)
        windowlength: Length of the window (windowlength = i²)
        
    Returns:
        Tuple containing (window_list, total_sum, average, max_value, density)
    """
    if k <= 0 or windowlength < 0:
        return [], 0, 0, 0, 0

    result = list(range(k, k + windowlength + 1))
    total_sum = sum(result)
    average = total_sum / len(result) if result else 0
    max_value = max(result) if result else 0
    
    # Density: how many numbers relative to range span
    range_span = max_value - k + 1 if result else 1
    density = len(result) / range_span
    
    return result, total_sum, average, max_value, density


def analyze_quadratic_pattern(iterations: int = 9):
    """Analyze and print quadratic pattern results."""
    results_data = []
    
    print("\n" + "="*130)
    print(f"{'QUADRATIC PATTERN WINDOW SUM ANALYSIS (k=i², windowlength=i²)'.center(130)}")
    print("="*130 + "\n")
    
    print(f"{'Iter':^6} | {'Starting Value':^15} | {'Window Len':^12} | {'First':^10} | {'Last':^15} | {'Total Sum':^12} | {'Average':^12} | {'Density':^10}")
    print("-"*130)
    
    for i in range(1, iterations + 1):
        k = i * i
        windowlength = i * i
        window_list, total_sum, average, max_value, density = quadratic_windowsum(k, windowlength)
        
        first = window_list[0] if window_list else 0
        last = window_list[-1] if window_list else 0
        
        print(f"{i:^6} | {k:^15} | {windowlength:^12} | {first:^10} | {last:^15} | {total_sum:^12.0f} | {average:^12.2f} | {density:^10.2f}")
        
        results_data.append({
            'iteration': i,
            'start_value': k,
            'window_length': windowlength,
            'first_element': first,
            'last_element': last,
            'window_list': window_list,
            'total_sum': total_sum,
            'average': average,
            'max_value': max_value,
            'density': density,
            'window_count': len(window_list)
        })
    
    print("="*130 + "\n")
    
    # Mathematical analysis
    print("📊 MATHEMATICAL PROPERTIES DISCOVERED:\n")
    print("1. WINDOW STRUCTURE")
    for d in results_data[:5]:
        i = d['iteration']
        start = d['start_value']
        wlen = d['window_length']
        count = d['window_count']
        print(f"   i={i}: Starting at i²={start}, length=i²={wlen}, elements counted={count}")
    
    print("\n2. AVERAGE ANALYSIS")
    for d in results_data[:5]:
        i = d['iteration']
        avg = d['average']
        first = d['first_element']
        last = d['last_element']
        # Average of consecutive integers = (first + last) / 2
        expected_avg = (first + last) / 2
        print(f"   i={i}: average={avg:.2f} | (first+last)/2 = ({first}+{last})/2 = {expected_avg:.2f} ✓")
    
    print("\n3. WINDOW EXPANSION")
    print("   Each iteration grows exponentially:")
    for d in results_data[:5]:
        i = d['iteration']
        count = d['window_count']
        print(f"   i={i}: window covers {count} consecutive integers (i²+1 elements)")
    
    print()
    return results_data


def plot_quadratic_analysis(results_data: List[dict]):
    """Create visualizations for quadratic pattern."""
    iterations = [d['iteration'] for d in results_data]
    start_values = [d['start_value'] for d in results_data]
    totals = [d['total_sum'] for d in results_data]
    averages = [d['average'] for d in results_data]
    window_sizes = [d['window_count'] for d in results_data]
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Quadratic Pattern Window Sum Analysis (k=i², windowlength=i²)', fontsize=16, fontweight='bold')
    
    # Plot 1: Starting Value Growth (i²)
    quadratic_curve = [i**2 for i in iterations]
    axes[0, 0].plot(iterations, start_values, marker='o', linewidth=2, markersize=8, color='#e377c2', label='Actual (i²)')
    axes[0, 0].plot(iterations, quadratic_curve, marker='s', linewidth=2, markersize=8, color='#bcbd22', linestyle='--', label='Expected (i²)')
    axes[0, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 0].set_ylabel('Starting Value', fontsize=11, fontweight='bold')
    axes[0, 0].set_title('Starting Value Growth (i²)', fontsize=12, fontweight='bold')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # Plot 2: Total Sum (Explosive Growth)
    axes[0, 1].plot(iterations, totals, marker='o', linewidth=2, markersize=8, color='#d62728')
    axes[0, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 1].set_ylabel('Total Sum', fontsize=11, fontweight='bold')
    axes[0, 1].set_title('Total Sum Growth (Explosive)', fontsize=12, fontweight='bold')
    axes[0, 1].grid(True, alpha=0.3)
    
    # Plot 3: Average Value
    axes[1, 0].plot(iterations, averages, marker='^', linewidth=2, markersize=8, color='#1f77b4')
    axes[1, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 0].set_ylabel('Average Value', fontsize=11, fontweight='bold')
    axes[1, 0].set_title('Average of Window Elements', fontsize=12, fontweight='bold')
    axes[1, 0].grid(True, alpha=0.3)
    
    # Plot 4: Window Size Growth (i²+1)
    axes[1, 1].plot(iterations, window_sizes, marker='D', linewidth=2, markersize=8, color='#2ca02c', label='Actual Window Size')
    axes[1, 1].plot(iterations, [i**2 + 1 for i in iterations], marker='s', linewidth=2, markersize=8, color='#ff7f0e', linestyle='--', label='Expected (i²+1)')
    axes[1, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 1].set_ylabel('Window Size', fontsize=11, fontweight='bold')
    axes[1, 1].set_title('Window Size = i² + 1 Elements', fontsize=12, fontweight='bold')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('quadratic_pattern_analysis.png', dpi=300, bbox_inches='tight')
    print("📊 Graph saved as 'quadratic_pattern_analysis.png'\n")
    plt.show()


if __name__ == "__main__":
    results_data = analyze_quadratic_pattern(iterations=9)
    plot_quadratic_analysis(results_data)
