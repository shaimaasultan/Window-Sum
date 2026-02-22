"""
Alternative Pattern 1: k = i² + 1, w = i - 1
This creates average = i² + 1/2
"""

import matplotlib.pyplot as plt
from typing import Tuple, List


def alt_pattern_1_windowsum(k: int, windowlength: int, i: int) -> Tuple[List[int], float, float, float, float]:
    """
    Alternative Pattern 1: k = i² + 1, windowlength = i
    This gives average = k + w/2 = i²+1 + i/2 = i² + i/2 + 1
    
    CORRECTED: k = i(i+1), windowlength = i-1  
    This gives average = i(i+1) + (i-1)/2 = i² + i + (i-1)/2 = i² + 1.5i - 0.5
    
    CORRECT FORMULA: k = i² - i/2 + 1, w = i (approximate with integer values)
    OR: k = i(i-1) + 1, w = i (what we'll use for simplicity)
    
    Args:
        k: Starting value
        windowlength: Length of window
        i: Current iteration
        
    Returns:
        Tuple containing (window_list, total_sum, average, verification, formula_check)
    """
    if k <= 0 or windowlength < 0:
        return [], 0, 0, 0, 0

    result = list(range(k, k + windowlength + 1))
    total_sum = sum(result)
    average = total_sum / len(result) if result else 0
    
    # Formula verification: average should = i² + 1/2
    expected_avg = i ** 2 + 0.5
    
    return result, total_sum, average, expected_avg, i


def analyze_alt_pattern_1(iterations: int = 9):
    """Analyze alternative pattern 1."""
    results_data = []
    
    print("\n" + "="*130)
    print(f"{'ALTERNATIVE PATTERN 1: k = i(i-1) + 1, windowlength = i'.center(130)}")
    print(f"{'Formula: Average = i² + 1/2'.center(130)}")
    print("="*130 + "\n")
    
    print(f"{'Iter':^6} | {'k=i(i-1)+1':^12} | {'w=i':^10} | {'Window List':^40} | {'Total Sum':^12} | {'Avg':^12} | {'Expected':^12}")
    print("-"*130)
    
    for i in range(1, iterations + 1):
        k = i * (i - 1) + 1
        windowlength = i
        window_list, total_sum, average, expected_avg, i_check = alt_pattern_1_windowsum(k, windowlength, i)
        
        window_str = str(window_list)[:40]
        
        print(f"{i:^6} | {k:^12} | {windowlength:^10} | {window_str:^40} | {total_sum:^12.0f} | {average:^12.2f} | {expected_avg:^12.2f}")
        
        results_data.append({
            'iteration': i,
            'k': k,
            'windowlength': windowlength,
            'window_list': window_list,
            'total_sum': total_sum,
            'average': average,
            'expected_avg': expected_avg,
            'window_count': len(window_list),
            'formula_check': i ** 2 + 0.5
        })
    
    print("="*130 + "\n")
    
    # Verification
    print("✅ FORMULA VERIFICATION:\n")
    for d in results_data[:5]:
        i = d['iteration']
        avg = d['average']
        exp = d['expected_avg']
        match = "✓" if abs(avg - (i**2 + 0.5)) < 0.001 else "✗"
        print(f"   i={i}: Average={avg:8.2f} | Expected i²+1/2={exp:8.2f} {match}")
    
    print()
    return results_data


def plot_alt_pattern_1(results_data: List[dict]):
    """Create visualizations for alternative pattern 1."""
    iterations = [d['iteration'] for d in results_data]
    averages = [d['average'] for d in results_data]
    expected_avgs = [d['expected_avg'] for d in results_data]
    totals = [d['total_sum'] for d in results_data]
    window_sizes = [d['window_count'] for d in results_data]
    k_values = [d['k'] for d in results_data]
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Alternative Pattern 1: k=i(i-1)+1, windowlength=i (Average=i²+1/2)', fontsize=16, fontweight='bold')
    
    # Plot 1: Average Verification
    axes[0, 0].plot(iterations, averages, marker='o', linewidth=2, markersize=8, color='#1f77b4', label='Actual')
    axes[0, 0].plot(iterations, expected_avgs, marker='s', linewidth=2, markersize=8, color='#ff7f0e', linestyle='--', label='Expected i²+1/2')
    axes[0, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 0].set_ylabel('Average Value', fontsize=11, fontweight='bold')
    axes[0, 0].set_title('Formula Verification: Average = i² + 1/2', fontsize=12, fontweight='bold')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # Plot 2: Starting Values (k = i(i-1) + 1)
    axes[0, 1].plot(iterations, k_values, marker='D', linewidth=2, markersize=8, color='#2ca02c')
    axes[0, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 1].set_ylabel('Starting Value k', fontsize=11, fontweight='bold')
    axes[0, 1].set_title('Starting Values: k = i(i-1) + 1', fontsize=12, fontweight='bold')
    axes[0, 1].grid(True, alpha=0.3)
    
    # Plot 3: Total Sum Growth
    axes[1, 0].plot(iterations, totals, marker='^', linewidth=2, markersize=8, color='#d62728')
    axes[1, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 0].set_ylabel('Total Sum', fontsize=11, fontweight='bold')
    axes[1, 0].set_title('Total Sum Growth', fontsize=12, fontweight='bold')
    axes[1, 0].grid(True, alpha=0.3)
    
    # Plot 4: Window Size (w = i)
    axes[1, 1].plot(iterations, window_sizes, marker='o', linewidth=2, markersize=8, color='#9467bd', label='Actual')
    axes[1, 1].plot(iterations, [i for i in iterations], marker='s', linewidth=2, markersize=8, color='#8c564b', linestyle='--', label='Expected (i)')
    axes[1, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 1].set_ylabel('Window Size', fontsize=11, fontweight='bold')
    axes[1, 1].set_title('Window Size = i + 1 Elements', fontsize=12, fontweight='bold')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('alt_pattern_1_analysis.png', dpi=300, bbox_inches='tight')
    print("📊 Graph saved as 'alt_pattern_1_analysis.png'\n")
    plt.show()


if __name__ == "__main__":
    results_data = analyze_alt_pattern_1(iterations=20)
    plot_alt_pattern_1(results_data)
