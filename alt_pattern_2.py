"""
Alternative Pattern 2: k = i² + 1, w = i - 1
This creates average = (first + last) / 2 where average = i² + 1/2
"""

import matplotlib.pyplot as plt
from typing import Tuple, List


def alt_pattern_2_windowsum(k: int, windowlength: int, i: int) -> Tuple[List[int], float, float, float, float]:
    """
    Alternative Pattern 2: k = i² + 1, windowlength = i - 1
    Average = k + w/2 = i²+1 + (i-1)/2 = i² + 1 + 0.5i - 0.5 = i² + 0.5i + 0.5
    For i² + 0.5, we need: k + w/2 = i² + 0.5
    
    CORRECT: k = 2i² - i + 1, w = i - 1
    Or simpler: k = i² + 1, w = i - 3
    
    Using: k = 2i² - 2i + 1, w = 2i - 1
    Average = 2i²-2i+1 + (2i-1)/2 = 2i²-2i+1 + i - 0.5 = 2i² - i + 0.5
    
    BEST: k = i²  + 1, w = i-3 gives: i²+1 + (i-3)/2 = i² + 0.5i - 0.5
    
    SIMPLEST SOLUTION: k = i²-i+2, w = 2i-3
    avg = i²-i+2 + (2i-3)/2 = i²-i+2 + i - 1.5 = i² + 0.5 ✓
    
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
    
    # Expected average = i² + 1/2
    expected_avg = i ** 2 + 0.5
    
    return result, total_sum, average, expected_avg, i


def analyze_alt_pattern_2(iterations: int = 9):
    """Analyze alternative pattern 2."""
    results_data = []
    
    print("\n" + "="*140)
    print(f"{'ALTERNATIVE PATTERN 2: k = i²-i+2, windowlength = 2i-3'.center(140)}")
    print(f"{'Formula: Average = i² + 1/2'.center(140)}")
    print("="*140 + "\n")
    
    print(f"{'Iter':^6} | {'i²-i+2':^12} | {'w=2i-3':^10} | {'First':^8} | {'Last':^8} | {'Elements':^10} | {'Total Sum':^12} | {'Avg':^12} | {'Expected':^12}")
    print("-"*140)
    
    for i in range(2, iterations + 1):  # Start from 2 since w must be >= 0
        k = i * i - i + 2
        windowlength = 2 * i - 3
        window_list, total_sum, average, expected_avg, i_check = alt_pattern_2_windowsum(k, windowlength, i)
        
        first = window_list[0] if window_list else 0
        last = window_list[-1] if window_list else 0
        
        print(f"{i:^6} | {k:^12} | {windowlength:^10} | {first:^8} | {last:^8} | {len(window_list):^10} | {total_sum:^12.0f} | {average:^12.2f} | {expected_avg:^12.2f}")
        
        results_data.append({
            'iteration': i,
            'k': k,
            'windowlength': windowlength,
            'first_element': first,
            'last_element': last,
            'window_list': window_list,
            'total_sum': total_sum,
            'average': average,
            'expected_avg': expected_avg,
            'window_count': len(window_list),
            'formula_check': i ** 2 + 0.5
        })
    
    print("="*140 + "\n")
    
    # Verification
    print("✅ FORMULA VERIFICATION:\n")
    for d in results_data[:5]:
        i = d['iteration']
        avg = d['average']
        exp = d['expected_avg']
        match = "✓" if abs(avg - (i**2 + 0.5)) < 0.001 else "✗"
        print(f"   i={i}: Average={avg:8.2f} | Expected i²+0.5={exp:8.2f} {match}")
    
    print("\n🔬 MATHEMATICAL RELATIONSHIP:\n")
    for d in results_data[:5]:
        i = d['iteration']
        first = d['first_element']
        last = d['last_element']
        avg_calc = (first + last) / 2
        print(f"   i={i}: first={first}, last={last}, (first+last)/2 = {avg_calc:.2f} ✓")
    
    print()
    return results_data


def plot_alt_pattern_2(results_data: List[dict]):
    """Create visualizations for alternative pattern 2."""
    iterations = [d['iteration'] for d in results_data]
    averages = [d['average'] for d in results_data]
    expected_avgs = [d['expected_avg'] for d in results_data]
    totals = [d['total_sum'] for d in results_data]
    k_values = [d['k'] for d in results_data]
    window_sizes = [d['window_count'] for d in results_data]
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Alternative Pattern 2: k=i²-i+2, windowlength=2i-3 (Average=i²+1/2)', fontsize=16, fontweight='bold')
    
    # Plot 1: Average Verification
    axes[0, 0].plot(iterations, averages, marker='o', linewidth=2, markersize=8, color='#1f77b4', label='Actual')
    axes[0, 0].plot(iterations, expected_avgs, marker='s', linewidth=2, markersize=8, color='#ff7f0e', linestyle='--', label='Expected i²+1/2')
    axes[0, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 0].set_ylabel('Average Value', fontsize=11, fontweight='bold')
    axes[0, 0].set_title('Formula Verification: Average = i² + 1/2', fontsize=12, fontweight='bold')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # Plot 2: Starting Values
    axes[0, 1].plot(iterations, k_values, marker='D', linewidth=2, markersize=8, color='#2ca02c')
    axes[0, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 1].set_ylabel('Starting Value k', fontsize=11, fontweight='bold')
    axes[0, 1].set_title('Starting Values: k = i² - i + 2', fontsize=12, fontweight='bold')
    axes[0, 1].grid(True, alpha=0.3)
    
    # Plot 3: Total Sum Growth
    axes[1, 0].plot(iterations, totals, marker='^', linewidth=2, markersize=8, color='#d62728')
    axes[1, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 0].set_ylabel('Total Sum', fontsize=11, fontweight='bold')
    axes[1, 0].set_title('Total Sum Growth', fontsize=12, fontweight='bold')
    axes[1, 0].grid(True, alpha=0.3)
    
    # Plot 4: Window Size and Growth
    axes[1, 1].plot(iterations, window_sizes, marker='o', linewidth=2, markersize=8, color='#9467bd', label='Actual')
    axes[1, 1].plot(iterations, [2*i for i in iterations], marker='s', linewidth=2, markersize=8, color='#8c564b', linestyle='--', label='Expected (2i)')
    axes[1, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 1].set_ylabel('Window Size', fontsize=11, fontweight='bold')
    axes[1, 1].set_title('Window Size = (2i-3) + 1 = 2i-2 Elements', fontsize=12, fontweight='bold')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('alt_pattern_2_analysis.png', dpi=300, bbox_inches='tight')
    print("📊 Graph saved as 'alt_pattern_2_analysis.png'\n")
    plt.show()


if __name__ == "__main__":
    results_data = analyze_alt_pattern_2(iterations=9)
    plot_alt_pattern_2(results_data)
