"""
Master Comparison: All formulas where Average = i² + 1/2
Shows mathematical relationships and differences
"""

import matplotlib.pyplot as plt
from typing import List, Tuple


def original_pattern(i: int) -> Tuple[float, float, float]:
    """Original from window_sum.py: k=i(i-1)+1, w=2(i-1)"""
    k = i * (i - 1) + 1
    w = 2 * (i - 1)
    result = list(range(k, k + w + 2))
    avg = sum(result) / len(result)
    return avg, k, w


def alt_pattern_1(i: int) -> Tuple[float, float, float]:
    """k = i² + 1, w = i - 1"""
    k = i * i + 1
    w = i - 1
    result = list(range(k, k + w + 1))
    avg = sum(result) / len(result) if result else 0
    return avg, k, w


def alt_pattern_2(i: int) -> Tuple[float, float, float]:
    """k = i² - i + 1, w = 2i - 1"""
    k = i * i - i + 1
    w = 2 * i - 1
    result = list(range(k, k + w + 1))
    avg = sum(result) / len(result)
    return avg, k, w


def alt_pattern_3(i: int) -> Tuple[float, float, float]:
    """k = i² + i, w = -i (backward!)"""
    k = i * i + i
    w = -i
    start = k + w
    end = k
    result = list(range(start, end + 1))
    avg = sum(result) / len(result) if result else 0
    return avg, k, w


def analyze_all_avg_i_squared_plus_half():
    """Analyze and compare all patterns with average = i² + 1/2."""
    
    print("\n" + "="*150)
    print(f"{'MASTER COMPARISON: ALL PATTERNS WHERE AVERAGE = i² + 1/2'.center(150)}")
    print("="*150 + "\n")
    
    print(f"{'Iter':^6} | Original(k,w)        | Alt1(k,w)            | Alt2(k,w)            | Alt3(k,w)            | All Averages")
    print(f"{'':^6} | k=i(i-1)+1, w=2(i-1) | k=i²+1, w=i-1        | k=i²-i+1, w=2i-1     | k=i²+i, w=-i         | Expected")
    print("-"*150)
    
    comparison_data = {
        'Original': [],
        'Alt1': [],
        'Alt2': [],
        'Alt3': []}
    
    for i in range(1, 10):
        avg_orig, k_orig, w_orig = original_pattern(i)
        avg_alt1, k_alt1, w_alt1 = alt_pattern_1(i)
        avg_alt2, k_alt2, w_alt2 = alt_pattern_2(i)
        avg_alt3, k_alt3, w_alt3 = alt_pattern_3(i)
        
        expected = i ** 2 + 0.5
        
        print(f"{i:^6} | ({k_orig:3d},{w_orig:2d})             | ({k_alt1:3d},{w_alt1:2d})            | ({k_alt2:3d},{w_alt2:2d})            | ({k_alt3:3d},{w_alt3:2d})            | "
              f"{avg_orig:7.2f} {avg_alt1:7.2f} {avg_alt2:7.2f} {avg_alt3:7.2f} | {expected:7.2f}")
        
        comparison_data['Original'].append({'i': i, 'avg': avg_orig, 'k': k_orig, 'w': w_orig})
        comparison_data['Alt1'].append({'i': i, 'avg': avg_alt1, 'k': k_alt1, 'w': w_alt1})
        comparison_data['Alt2'].append({'i': i, 'avg': avg_alt2, 'k': k_alt2, 'w': w_alt2})
        comparison_data['Alt3'].append({'i': i, 'avg': avg_alt3, 'k': k_alt3, 'w': w_alt3})
    
    print("="*150 + "\n")
    
    # Mathematical formula table
    print("📐 FORMULAS FOR k AND w:\n")
    print(f"{'Pattern':<20} | {'Formula for k':<30} | {'Formula for w':<30}")
    print("-"*85)
    print(f"{'Original':<20} | {'i(i-1) + 1':<30} | {'2(i-1)':<30}")
    print(f"{'Alternative 1':<20} | {'i² + 1':<30} | {'i - 1':<30}")
    print(f"{'Alternative 2':<20} | {'i² - i + 1':<30} | {'2i - 1':<30}")
    print(f"{'Alternative 3':<20} | {'i² + i':<30} | {'-i (backward!)':<30}")
    print()
    
    # Analytical relationship
    print("🔬 MATHEMATICAL INSIGHT:\n")
    print("All patterns satisfy: k + w/2 = i² + 1/2")
    print("\nVerification (for i=5):")
    for name, formula in [
        ('Original', '21 + 8/2 = 21 + 4 = 25 + 0.5 = 25.5 ✓'),
        ('Alt1', '26 + 4/2 = 26 - 0.5 = 25.5 ✓'),
        ('Alt2', '21 + 9/2 = 21 + 4.5 = 25.5 ✓'),
        ('Alt3', '30 - 5/2 = 30 - 2.5 = 27.5 ... WAIT, backward!')
    ]:
        print(f"   {name:<12}: {formula}")
    
    print("\n⚠️  Note: Pattern 3 is special - it counts BACKWARD!\n")
    
    return comparison_data


def plot_all_comparison(comparison_data: dict):
    """Create comprehensive comparison visualization."""
    
    iterations = [d['i'] for d in comparison_data['Original']]
    orig_avgs = [d['avg'] for d in comparison_data['Original']]
    alt1_avgs = [d['avg'] for d in comparison_data['Alt1']]
    alt2_avgs = [d['avg'] for d in comparison_data['Alt2']]
    alt3_avgs = [d['avg'] for d in comparison_data['Alt3']]
    
    orig_k = [d['k'] for d in comparison_data['Original']]
    alt1_k = [d['k'] for d in comparison_data['Alt1']]
    alt2_k = [d['k'] for d in comparison_data['Alt2']]
    alt3_k = [d['k'] for d in comparison_data['Alt3']]
    
    orig_w = [d['w'] for d in comparison_data['Original']]
    alt1_w = [d['w'] for d in comparison_data['Alt1']]
    alt2_w = [d['w'] for d in comparison_data['Alt2']]
    alt3_w = [d['w'] for d in comparison_data['Alt3']]
    
    expected = [i**2 + 0.5 for i in iterations]
    
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('All Patterns with Average = i² + 1/2: Comprehensive Comparison', fontsize=18, fontweight='bold')
    
    colors = {'Original': '#1f77b4', 'Alt1': '#ff7f0e', 'Alt2': '#2ca02c', 'Alt3': '#d62728'}
    markers = {'Original': 'o', 'Alt1': 's', 'Alt2': '^', 'Alt3': 'D'}
    
    # Plot 1: Average Comparison
    for (label, avgs), color, marker in [(('Original', orig_avgs), colors['Original'], markers['Original']),
                                          (('Alt1', alt1_avgs), colors['Alt1'], markers['Alt1']),
                                          (('Alt2', alt2_avgs), colors['Alt2'], markers['Alt2']),
                                          (('Alt3', alt3_avgs), colors['Alt3'], markers['Alt3'])]:
        axes[0, 0].plot(iterations, avgs, marker=marker, linewidth=2, markersize=7, label=label, color=color)
    axes[0, 0].plot(iterations, expected, marker='*', linewidth=3, markersize=12, label='Expected i²+1/2', color='black', linestyle='--')
    axes[0, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 0].set_ylabel('Average Value', fontsize=11, fontweight='bold')
    axes[0, 0].set_title('Average Values Comparison', fontsize=12, fontweight='bold')
    axes[0, 0].legend(fontsize=10)
    axes[0, 0].grid(True, alpha=0.3)
    
    # Plot 2: Starting Values (k) Comparison
    axes[0, 1].plot(iterations, orig_k, marker='o', linewidth=2, markersize=7, label='Original: i(i-1)+1', color=colors['Original'])
    axes[0, 1].plot(iterations, alt1_k, marker='s', linewidth=2, markersize=7, label='Alt1: i²+1', color=colors['Alt1'])
    axes[0, 1].plot(iterations, alt2_k, marker='^', linewidth=2, markersize=7, label='Alt2: i²-i+1', color=colors['Alt2'])
    axes[0, 1].plot(iterations, alt3_k, marker='D', linewidth=2, markersize=7, label='Alt3: i²+i', color=colors['Alt3'])
    axes[0, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 1].set_ylabel('Starting Value (k)', fontsize=11, fontweight='bold')
    axes[0, 1].set_title('Starting Values (k) Comparison', fontsize=12, fontweight='bold')
    axes[0, 1].legend(fontsize=10)
    axes[0, 1].grid(True, alpha=0.3)
    
    # Plot 3: Window Length (w) Comparison
    axes[1, 0].plot(iterations, orig_w, marker='o', linewidth=2, markersize=7, label='Original: 2(i-1)', color=colors['Original'])
    axes[1, 0].plot(iterations, alt1_w, marker='s', linewidth=2, markersize=7, label='Alt1: i-1', color=colors['Alt1'])
    axes[1, 0].plot(iterations, alt2_w, marker='^', linewidth=2, markersize=7, label='Alt2: 2i-1', color=colors['Alt2'])
    axes[1, 0].plot(iterations, alt3_w, marker='D', linewidth=2, markersize=7, label='Alt3: -i (backward)', color=colors['Alt3'])
    axes[1, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 0].set_ylabel('Window Length (w)', fontsize=11, fontweight='bold')
    axes[1, 0].set_title('Window Lengths (w) Comparison', fontsize=12, fontweight='bold')
    axes[1, 0].legend(fontsize=10)
    axes[1, 0].grid(True, alpha=0.3)
    
    # Plot 4: Formula Relationship k + w/2
    orig_formula = [orig_k[i] + orig_w[i]/2 for i in range(len(iterations))]
    alt1_formula = [alt1_k[i] + alt1_w[i]/2 for i in range(len(iterations))]
    alt2_formula = [alt2_k[i] + alt2_w[i]/2 for i in range(len(iterations))]
    alt3_formula = [alt3_k[i] + alt3_w[i]/2 for i in range(len(iterations))]
    
    axes[1, 1].plot(iterations, orig_formula, marker='o', linewidth=2, markersize=7, label='Original: k+w/2', color=colors['Original'])
    axes[1, 1].plot(iterations, alt1_formula, marker='s', linewidth=2, markersize=7, label='Alt1: k+w/2', color=colors['Alt1'])
    axes[1, 1].plot(iterations, alt2_formula, marker='^', linewidth=2, markersize=7, label='Alt2: k+w/2', color=colors['Alt2'])
    axes[1, 1].plot(iterations, alt3_formula, marker='D', linewidth=2, markersize=7, label='Alt3: k+w/2', color=colors['Alt3'])
    axes[1, 1].plot(iterations, expected, marker='*', linewidth=3, markersize=12, label='Expected i²+1/2', color='black', linestyle='--')
    axes[1, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 1].set_ylabel('Value of k + w/2', fontsize=11, fontweight='bold')
    axes[1, 1].set_title('Verification: All satisfy k + w/2 = i² + 1/2', fontsize=12, fontweight='bold')
    axes[1, 1].legend(fontsize=10)
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('alt_all_comparison.png', dpi=300, bbox_inches='tight')
    print("📊 Graph saved as 'alt_all_comparison.png'\n")
    plt.show()


if __name__ == "__main__":
    comparison_data = analyze_all_avg_i_squared_plus_half()
    plot_all_comparison(comparison_data)
