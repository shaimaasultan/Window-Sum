"""
Alternative Pattern 3: k = i² + i, w = -i
This creates average = i² + 1/2
"""

import matplotlib.pyplot as plt
from typing import Tuple, List


def alt_pattern_3_windowsum(k: int, windowlength: int, i: int) -> Tuple[List[int], float, float, float, float]:
    """
    Alternative Pattern 3: k = i² + i, windowlength = -i (goes backward!)
    
    Args:
        k: Starting value (k = i² + i)
        windowlength: Negative value (w = -i)
        i: Current iteration
        
    Returns:
        Tuple containing (window_list, total_sum, average, verification, formula_check)
    """
    if k <= 0 and windowlength >= 0:
        return [], 0, 0, 0, 0

    # For negative window length, we go backwards
    if windowlength < 0:
        start = k + windowlength
        end = k
        result = list(range(start, end + 1))
    else:
        result = list(range(k, k + windowlength + 1))
    
    total_sum = sum(result) if result else 0
    average = total_sum / len(result) if result else 0
    
    # Expected average = i² + 1/2
    expected_avg = i ** 2 + 0.5
    
    return result, total_sum, average, expected_avg, i


def analyze_alt_pattern_3(iterations: int = 9):
    """Analyze alternative pattern 3."""
    results_data = []
    
    print("\n" + "="*140)
    print(f"{'ALTERNATIVE PATTERN 3: k = i² + i, windowlength = -i (BACKWARD!)'.center(140)}")
    print(f"{'Formula: Average = i² + 1/2'.center(140)}")
    print("="*140 + "\n")
    
    print(f"{'Iter':^6} | {'i²+i':^10} | {'w=-i':^10} | {'Direction':^12} | {'First':^8} | {'Last':^8} | {'Count':^8} | {'Sum':^12} | {'Avg':^12} | {'Expected':^12}")
    print("-"*140)
    
    for i in range(1, iterations + 1):
        k = i * i + i
        windowlength = -i
        window_list, total_sum, average, expected_avg, i_check = alt_pattern_3_windowsum(k, windowlength, i)
        
        first = window_list[0] if window_list else 0
        last = window_list[-1] if window_list else 0
        direction = "Backward" if windowlength < 0 else "Forward"
        
        print(f"{i:^6} | {k:^10} | {windowlength:^10} | {direction:^12} | {first:^8} | {last:^8} | {len(window_list):^8} | {total_sum:^12.0f} | {average:^12.2f} | {expected_avg:^12.2f}")
        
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
            'window_count': len(window_list)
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
    
    print("\n🔍 INSIGHT (Backward Windows!):\n")
    for d in results_data[:5]:
        i = d['iteration']
        first = d['first_element']
        last = d['last_element']
        print(f"   i={i}: Window goes from {first} to {last}, centered around i²+0.5={i**2+0.5:.1f}")
    
    print()
    return results_data


def plot_alt_pattern_3(results_data: List[dict]):
    """Create visualizations for alternative pattern 3."""
    iterations = [d['iteration'] for d in results_data]
    averages = [d['average'] for d in results_data]
    expected_avgs = [d['expected_avg'] for d in results_data]
    totals = [d['total_sum'] for d in results_data]
    k_values = [d['k'] for d in results_data]
    window_sizes = [d['window_count'] for d in results_data]
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Alternative Pattern 3: k=i²+i, windowlength=-i (BACKWARD!) (Average=i²+1/2)', fontsize=16, fontweight='bold')
    
    # Plot 1: Average Verification
    axes[0, 0].plot(iterations, averages, marker='o', linewidth=2, markersize=8, color='#1f77b4', label='Actual')
    axes[0, 0].plot(iterations, expected_avgs, marker='s', linewidth=2, markersize=8, color='#ff7f0e', linestyle='--', label='Expected i²+1/2')
    axes[0, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 0].set_ylabel('Average Value', fontsize=11, fontweight='bold')
    axes[0, 0].set_title('Formula Verification: Average = i² + 1/2', fontsize=12, fontweight='bold')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # Plot 2: Starting Values (k = i² + i)
    axes[0, 1].plot(iterations, k_values, marker='D', linewidth=2, markersize=8, color='#2ca02c')
    axes[0, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 1].set_ylabel('Starting Value k (top of range)', fontsize=11, fontweight='bold')
    axes[0, 1].set_title('Starting Values: k = i² + i (Range goes backward)', fontsize=12, fontweight='bold')
    axes[0, 1].grid(True, alpha=0.3)
    
    # Plot 3: Total Sum Growth
    axes[1, 0].plot(iterations, totals, marker='^', linewidth=2, markersize=8, color='#d62728')
    axes[1, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 0].set_ylabel('Total Sum', fontsize=11, fontweight='bold')
    axes[1, 0].set_title('Total Sum Growth', fontsize=12, fontweight='bold')
    axes[1, 0].grid(True, alpha=0.3)
    
    # Plot 4: Window Size
    axes[1, 1].plot(iterations, window_sizes, marker='o', linewidth=2, markersize=8, color='#9467bd', label='Actual')
    axes[1, 1].plot(iterations, [i + 1 for i in iterations], marker='s', linewidth=2, markersize=8, color='#8c564b', linestyle='--', label='Expected (i+1)')
    axes[1, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 1].set_ylabel('Window Size', fontsize=11, fontweight='bold')
    axes[1, 1].set_title('Window Size = |-i| + 1 = i+1 Elements', fontsize=12, fontweight='bold')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('alt_pattern_3_analysis.png', dpi=300, bbox_inches='tight')
    print("📊 Graph saved as 'alt_pattern_3_analysis.png'\n")
    plt.show()


if __name__ == "__main__":
    results_data = analyze_alt_pattern_3(iterations=9)
    plot_alt_pattern_3(results_data)
