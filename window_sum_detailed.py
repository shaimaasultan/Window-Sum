"""
Window Sum - Detailed Format
Enhanced version of window_sum.py with detailed print output showing k and w explicitly
Uses the same logic as window_sum.py but with alt_pattern_1.py style formatting
"""

import matplotlib.pyplot as plt
from typing import Tuple, List


def windowsum(k: int, windowlength: int) -> Tuple[List[int], float, float, float, float, float]:
    """
    Generate a window of consecutive integers and calculate various statistical values.
    
    Args:
        k: Starting value for the range
        windowlength: Length of the window
        
    Returns:
        Tuple containing (window_list, total_sum, average, window_average, third_average, last_divided_by_2)
    """
    if k <= 0 or windowlength < 0:
        return [], 0, 0, 0, 0, 0

    result = list(range(k, (k + windowlength) + 2))
    total_sum = sum(result)
    average = total_sum / len(result)
    third_average = total_sum / 3.0
    last_div_2 = result[-1] / 2.0
    
    if windowlength == 0:
        window_average = 0
    else:
        window_average = total_sum / windowlength
    
    return result, total_sum, average, window_average, third_average, last_div_2


def print_results_detailed(iterations: int = 9):
    """Print formatted results for all iterations with detailed k and w columns."""
    results_data = []
    
    print("\n" + "="*140)
    print(f"{'WINDOW SUM ANALYSIS - DETAILED FORMAT'.center(140)}")
    print(f"{'Formula: k = i(i-1) + 1, w = 2(i-1), Average = i² + 0.5'.center(140)}")
    print("="*140 + "\n")
    
    print(f"{'Iter':^6} | {'k=i(i-1)+1':^14} | {'w=2(i-1)':^12} | {'Window List':^45} | {'Total Sum':^12} | {'Average':^12} | {'Expected':^12}")
    print("-"*140)
    
    for i in range(1, iterations + 1):
        k = i * (i - 1) + 1
        windowlength = 2 * (i - 1)
        window_list, total_sum, average, window_avg, third_avg, last_div2 = windowsum(k, windowlength)
        
        # Format window list for display
        window_str = str(window_list)[:45]
        
        # Expected average: i^2 + 0.5
        expected_avg = i ** 2 + 0.5
        
        print(f"{i:^6} | {k:^14} | {windowlength:^12} | {window_str:^45} | {total_sum:^12.0f} | {average:^12.2f} | {expected_avg:^12.2f}")
        
        results_data.append({
            'iteration': i,
            'k': k,
            'windowlength': windowlength,
            'window_list': window_list,
            'total_sum': total_sum,
            'average': average,
            'window_avg': window_avg,
            'third_avg': third_avg,
            'last_div2': last_div2,
            'expected_avg': expected_avg,
            'window_count': len(window_list)
        })
    
    print("="*140 + "\n")
    
    # Verification section
    print("✅ FORMULA VERIFICATION:\n")
    for d in results_data[:5]:
        i = d['iteration']
        avg = d['average']
        exp = d['expected_avg']
        match = "✓" if abs(avg - (i**2 + 0.5)) < 0.001 else "✗"
        print(f"   i={i}: Average={avg:8.2f} | Expected i²+0.5={exp:8.2f} {match}")
    
    print()
    return results_data


def plot_analysis(results_data: List[dict]):
    """Create visualizations of the analysis."""
    iterations = [d['iteration'] for d in results_data]
    totals = [d['total_sum'] for d in results_data]
    averages = [d['average'] for d in results_data]
    window_avgs = [d['window_avg'] for d in results_data]
    third_avgs = [d['third_avg'] for d in results_data]
    k_values = [d['k'] for d in results_data]
    windowlengths = [d['windowlength'] for d in results_data]
    
    # Expected average values (i^2 + 0.5)
    expected_avgs = [i**2 + 0.5 for i in iterations]
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Window Sum Analysis - k=i(i-1)+1, w=2(i-1), Average=i²+0.5', fontsize=16, fontweight='bold')
    
    # Plot 1: k and w Parameters
    ax1 = axes[0, 0]
    ax1_twin = ax1.twinx()
    line1 = ax1.plot(iterations, k_values, marker='o', linewidth=2, markersize=8, color='#1f77b4', label='k = i(i-1)+1')
    line2 = ax1_twin.plot(iterations, windowlengths, marker='s', linewidth=2, markersize=8, color='#ff7f0e', label='w = 2(i-1)')
    ax1.set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    ax1.set_ylabel('Starting Value k', fontsize=11, fontweight='bold', color='#1f77b4')
    ax1_twin.set_ylabel('Window Length w', fontsize=11, fontweight='bold', color='#ff7f0e')
    ax1.set_title('Parameters: k and w Growth', fontsize=12, fontweight='bold')
    ax1.grid(True, alpha=0.3)
    ax1.tick_params(axis='y', labelcolor='#1f77b4')
    ax1_twin.tick_params(axis='y', labelcolor='#ff7f0e')
    
    # Combine legends
    lines = line1 + line2
    labels = [l.get_label() for l in lines]
    ax1.legend(lines, labels, loc='upper left', fontsize=9)
    
    # Plot 2: Average vs Expected (i^2 + 0.5)
    axes[0, 1].plot(iterations, averages, marker='o', label='Actual Average', linewidth=2, markersize=8, color='#2ca02c')
    axes[0, 1].plot(iterations, expected_avgs, marker='s', label='Expected (i² + 0.5)', linewidth=2, markersize=8, color='#d62728', linestyle='--')
    axes[0, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 1].set_ylabel('Average Value', fontsize=11, fontweight='bold')
    axes[0, 1].set_title('Average Verification: Actual vs Expected', fontsize=12, fontweight='bold')
    axes[0, 1].legend(fontsize=10)
    axes[0, 1].grid(True, alpha=0.3)
    
    # Plot 3: Total Sum Growth
    axes[1, 0].plot(iterations, totals, marker='^', linewidth=2, markersize=8, color='#9467bd')
    axes[1, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 0].set_ylabel('Total Sum', fontsize=11, fontweight='bold')
    axes[1, 0].set_title('Total Sum Growth', fontsize=12, fontweight='bold')
    axes[1, 0].grid(True, alpha=0.3)
    
    # Plot 4: All Averages Comparison
    axes[1, 1].plot(iterations, averages, marker='o', label='Average', linewidth=2, markersize=8)
    axes[1, 1].plot(iterations, window_avgs, marker='s', label='Window Average', linewidth=2, markersize=8)
    axes[1, 1].plot(iterations, third_avgs, marker='^', label='Third Average', linewidth=2, markersize=8)
    axes[1, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 1].set_ylabel('Average Value', fontsize=11, fontweight='bold')
    axes[1, 1].set_title('All Averages Comparison', fontsize=12, fontweight='bold')
    axes[1, 1].legend(fontsize=10)
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('window_sum_detailed_analysis.png', dpi=300, bbox_inches='tight')
    print("📊 Graph saved as 'window_sum_detailed_analysis.png'\n")
    plt.show()


if __name__ == "__main__":
    # Print formatted results with detailed k and w columns
    results_data = print_results_detailed(iterations=9)
    
    # Generate visualizations
    plot_analysis(results_data)
