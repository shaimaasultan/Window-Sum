"""
Alternative Pattern 1: k = i², windowlength = 1
This creates average = i² + 0.5
Formula: k + w/2 = i² + 1/2
"""

import matplotlib.pyplot as plt
from typing import Tuple, List


def alt_pattern_1_windowsum(i: int) -> Tuple[List[int], float, float]:
    """
    Alternative Pattern 1: k = i², windowlength = 1
    Average = (i² + i² + 1) / 2 = (2i² + 1) / 2 = i² + 1/2 ✓
    
    Args:
        i: Current iteration
        
    Returns:
        Tuple containing (window_list, average, total_sum)
    """
    k = i * i
    windowlength = 1
    result = list(range(k, k + windowlength + 1))
    total_sum = sum(result)
    average = total_sum / len(result)
    
    return result, average, total_sum


def analyze_alt_pattern_1(iterations: int = 9):
    """Analyze alternative pattern 1."""
    results_data = []
    
    print("\n" + "="*110)
    print(f"{'ALTERNATIVE PATTERN 1: k = i², windowlength = 1'.center(110)}")
    print(f"{'Formula: Average = (i² + i²+1)/2 = i² + 1/2'.center(110)}")
    print("="*110 + "\n")
    
    print(f"{'Iter':^6} | {'k=i²':^10} | {'w=1':^6} | {'Window List':^20} | {'Total Sum':^12} | {'Avg':^12} | {'Expected':^12}")
    print("-"*110)
    
    for i in range(1, iterations + 1):
        window_list, average, total_sum = alt_pattern_1_windowsum(i)
        expected_avg = i ** 2 + 0.5
        
        window_str = str(window_list)[:20]
        
        print(f"{i:^6} | {i*i:^10} | {1:^6} | {window_str:^20} | {total_sum:^12.0f} | {average:^12.2f} | {expected_avg:^12.2f}")
        
        results_data.append({
            'iteration': i,
            'k': i * i,
            'windowlength': 1,
            'window_list': window_list,
            'total_sum': total_sum,
            'average': average,
            'expected_avg': expected_avg,
            'window_count': len(window_list)
        })
    
    print("="*110 + "\n")
    
    # Verification
    print("✅ FORMULA VERIFICATION:\n")
    for d in results_data[:7]:
        i = d['iteration']
        avg = d['average']
        exp = d['expected_avg']
        match = "✓" if abs(avg - exp) < 0.001 else "✗"
        print(f"   i={i}: Average={avg:8.2f} | Expected i²+0.5={exp:8.2f} {match}")
    
    print()
    return results_data


def plot_alt_pattern_1(results_data: List[dict]):
    """Create visualizations for alternative pattern 1."""
    iterations = [d['iteration'] for d in results_data]
    averages = [d['average'] for d in results_data]
    expected_avgs = [d['expected_avg'] for d in results_data]
    totals = [d['total_sum'] for d in results_data]
    k_values = [d['k'] for d in results_data]
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Alternative Pattern 1: k=i², windowlength=1 (Average=i²+1/2)', fontsize=16, fontweight='bold')
    
    # Plot 1: Average Verification
    axes[0, 0].plot(iterations, averages, marker='o', linewidth=2, markersize=8, color='#1f77b4', label='Actual')
    axes[0, 0].plot(iterations, expected_avgs, marker='s', linewidth=2, markersize=8, color='#ff7f0e', linestyle='--', label='Expected i²+0.5')
    axes[0, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 0].set_ylabel('Average Value', fontsize=11, fontweight='bold')
    axes[0, 0].set_title('Formula Verification: Average = i² + 1/2', fontsize=12, fontweight='bold')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # Plot 2: Starting Values (k = i²)
    axes[0, 1].plot(iterations, k_values, marker='D', linewidth=2, markersize=8, color='#2ca02c')
    axes[0, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 1].set_ylabel('Starting Value k', fontsize=11, fontweight='bold')
    axes[0, 1].set_title('Starting Values: k = i²', fontsize=12, fontweight='bold')
    axes[0, 1].grid(True, alpha=0.3)
    
    # Plot 3: Total Sum Growth
    axes[1, 0].plot(iterations, totals, marker='^', linewidth=2, markersize=8, color='#d62728')
    axes[1, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 0].set_ylabel('Total Sum', fontsize=11, fontweight='bold')
    axes[1, 0].set_title('Total Sum Growth (2i² + 1)', fontsize=12, fontweight='bold')
    axes[1, 0].grid(True, alpha=0.3)
    
    # Plot 4: Window Structure
    window_counts = [d['window_count'] for d in results_data]
    axes[1, 1].bar(iterations, window_counts, color='#9467bd', alpha=0.7)
    axes[1, 1].axhline(y=2, color='#8c564b', linestyle='--', linewidth=2, label='Always 2 elements')
    axes[1, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 1].set_ylabel('Number of Elements', fontsize=11, fontweight='bold')
    axes[1, 1].set_title('Window Size = 2 (constant)', fontsize=12, fontweight='bold')
    axes[1, 1].set_ylim([0, 3])
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig('alt_pattern_1_analysis.png', dpi=300, bbox_inches='tight')
    print("📊 Graph saved as 'alt_pattern_1_analysis.png'\n")
    plt.show()


if __name__ == "__main__":
    results_data = analyze_alt_pattern_1(iterations=20)
    plot_alt_pattern_1(results_data)
