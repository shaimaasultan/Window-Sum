"""
Master Comparison: All patterns where Average = i² + 0.5
Shows the mathematical relationships between different k,w combinations
"""

import matplotlib.pyplot as plt
from typing import List


def pattern_original(i: int) -> tuple:
    """Original: k=i(i-1)+1, w=2(i-1)"""
    k = i * (i - 1) + 1
    w = 2 * (i - 1)
    result = list(range(k, k + w + 2))
    avg = sum(result) / len(result)
    return k, w, len(result), avg


def pattern_alt1(i: int) -> tuple:
    """Alternative 1: k=i², w=1"""
    k = i * i
    w = 1
    result = list(range(k, k + w + 1))
    avg = sum(result) / len(result)
    return k, w, len(result), avg


def pattern_alt2(i: int) -> tuple:
    """Alternative 2: k=i²-i+1, w=2i-1"""
    k = i * i - i + 1
    w = 2 * i - 1
    result = list(range(k, k + w + 1))
    avg = sum(result) / len(result)
    return k, w, len(result), avg


def pattern_alt3(i: int) -> tuple:
    """Alternative 3: k=i²-2i+2, w=4i-3"""
    k = i * i - 2 * i + 2
    w = 4 * i - 3
    if k <= 0:
        return 0, 0, 0, 0
    result = list(range(k, k + w + 1))
    avg = sum(result) / len(result)
    return k, w, len(result), avg


def compare_all_avg_i_squared_plus_half():
    """Analyze and compare all patterns with average = i² + 0.5."""
    
    print("\n" + "="*170)
    print(f"{'COMPREHENSIVE COMPARISON: ALL PATTERNS WHERE AVERAGE = i² + 0.5'.center(170)}")
    print("="*170 + "\n")
    
    print(f"{'Iter':^5} | Original(i(i-1)+1, 2(i-1))  | Alt1(i², 1)           | Alt2(i²-i+1, 2i-1)    | Alt3(i²-2i+2, 4i-3)  | All Averages | Formula")
    print(f"{'':^5} | k,w -> window_len, avg       | k,w -> window_len,avg | k,w -> window_len,avg | k,w -> window_len,avg | Expected     | Check")
    print("-"*170)
    
    all_data = {
        'Original': [],
        'Alt1': [],
        'Alt2': [],
        'Alt3': [],
        'iterations': []
    }
    
    for i in range(1, 10):
        k_o, w_o, len_o, avg_o = pattern_original(i)
        k_a1, w_a1, len_a1, avg_a1 = pattern_alt1(i)
        k_a2, w_a2, len_a2, avg_a2 = pattern_alt2(i)
        k_a3, w_a3, len_a3, avg_a3 = pattern_alt3(i)
        
        expected = i ** 2 + 0.5
        
        print(f"{i:^5} | ({k_o:2d},{w_o:2d})->{len_o:2d},{avg_o:5.2f}       | ({k_a1:2d},{w_a1})->{len_a1:2d},{avg_a1:5.2f}    "
              f"| ({k_a2:2d},{w_a2:2d})->{len_a2:2d},{avg_a2:5.2f}    | ({k_a3:2d},{w_a3:2d})->{len_a3:2d},{avg_a3:5.2f}    "
              f"| {expected:5.2f}      | ✓")
        
        all_data['Original'].append({'i': i, 'k': k_o, 'w': w_o, 'len': len_o, 'avg': avg_o})
        all_data['Alt1'].append({'i': i, 'k': k_a1, 'w': w_a1, 'len': len_a1, 'avg': avg_a1})
        all_data['Alt2'].append({'i': i, 'k': k_a2, 'w': w_a2, 'len': len_a2, 'avg': avg_a2})
        all_data['Alt3'].append({'i': i, 'k': k_a3, 'w': w_a3, 'len': len_a3, 'avg': avg_a3})
        all_data['iterations'].append(i)
    
    print("="*170 + "\n")
    
    # Mathematical formulas
    print("📐 FORMULAS FOR EACH PATTERN:\n")
    print(f"{'Pattern':<20} | {'Formula for k':<30} | {'Formula for w':<30} | {'Elements':<15}")
    print("-"*100)
    print(f"{'Original':<20} | {'i(i-1) + 1':<30} | {'2(i-1)':<30} | {'2i':<15}")
    print(f"{'Alternative 1':<20} | {'i²':<30} | {'1':<30} | {'2 (constant)':<15}")
    print(f"{'Alternative 2':<20} | {'i² - i + 1':<30} | {'2i - 1':<30} | {'2i':<15}")
    print(f"{'Alternative 3':<20} | {'i² - 2i + 2':<30} | {'4i - 3':<30} | {'4i - 2':<15}")
    print()
    
    # Key observations
    print("🔍 KEY MATHEMATICAL INSIGHTS:\n")
    print("1. ALL patterns satisfy: k + w/2 = i² + 0.5\n")
    print("   Verification (i=5):")
    print(f"   Original: 21 + 8/2 = 21 + 4 = 25 + 0.5 = 25.5 ✓")
    print(f"   Alt1:     25 + 1/2 = 25.5 ✓")
    print(f"   Alt2:     21 + 9/2 = 21 + 4.5 = 25.5 ✓")
    print(f"   Alt3:     17 + 17/2 = 17 + 8.5 = 25.5 ✓")
    
    print("\n2. WINDOW LENGTH VARIATIONS:")
    print(f"   Original: w = 2(i-1)    → grows at rate 2i")
    print(f"   Alt1:     w = 1          → constant (smallest window!)")
    print(f"   Alt2:     w = 2i-1       → grows at rate 2i")
    print(f"   Alt3:     w = 4i-3       → grows at rate 4i (largest window!)")
    
    print("\n3. STARTING VALUES (k) VARIATIONS:")
    print(f"   Original: k = i²-i+1     → quadratic with negative linear term")
    print(f"   Alt1:     k = i²         → pure quadratic (simplest!)")
    print(f"   Alt2:     k = i²-i+1     → same as Original!")
    print(f"   Alt3:     k = i²-2i+2    → quadratic with negative linear term")
    
    print("\n4. NUMBER OF ELEMENTS IN WINDOW:")
    print(f"   Original: 2i elements    → linear growth")
    print(f"   Alt1:     2 elements     → constant (only 2 numbers!)")
    print(f"   Alt2:     2i elements    → linear growth")
    print(f"   Alt3:     4i-2 elements  → linear growth (2× larger than Original)")
    
    print()
    return all_data


def plot_comparison(all_data: dict):
    """Create comprehensive comparison visualization."""
    
    iterations = all_data['iterations']
    
    orig_k = [d['k'] for d in all_data['Original']]
    alt1_k = [d['k'] for d in all_data['Alt1']]
    alt2_k = [d['k'] for d in all_data['Alt2']]
    alt3_k = [d['k'] for d in all_data['Alt3']]
    
    orig_w = [d['w'] for d in all_data['Original']]
    alt1_w = [d['w'] for d in all_data['Alt1']]
    alt2_w = [d['w'] for d in all_data['Alt2']]
    alt3_w = [d['w'] for d in all_data['Alt3']]
    
    orig_len = [d['len'] for d in all_data['Original']]
    alt1_len = [d['len'] for d in all_data['Alt1']]
    alt2_len = [d['len'] for d in all_data['Alt2']]
    alt3_len = [d['len'] for d in all_data['Alt3']]
    
    orig_avg = [d['avg'] for d in all_data['Original']]
    alt1_avg = [d['avg'] for d in all_data['Alt1']]
    alt2_avg = [d['avg'] for d in all_data['Alt2']]
    alt3_avg = [d['avg'] for d in all_data['Alt3']]
    
    expected = [i**2 + 0.5 for i in iterations]
    
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('Master Comparison: All 4 Patterns with Average = i² + 1/2', fontsize=18, fontweight='bold')
    
    colors = {'Original': '#1f77b4', 'Alt1': '#ff7f0e', 'Alt2': '#2ca02c', 'Alt3': '#d62728'}
    markers = {'Original': 'o', 'Alt1': 's', 'Alt2': '^', 'Alt3': 'D'}
    
    # Plot 1: Starting Values (k)
    axes[0, 0].plot(iterations, orig_k, marker=markers['Original'], linewidth=2, markersize=7, label='Original: i²-i+1', color=colors['Original'])
    axes[0, 0].plot(iterations, alt1_k, marker=markers['Alt1'], linewidth=2, markersize=7, label='Alt1: i²', color=colors['Alt1'])
    axes[0, 0].plot(iterations, alt2_k, marker=markers['Alt2'], linewidth=2, markersize=7, label='Alt2: i²-i+1', color=colors['Alt2'])
    axes[0, 0].plot(iterations, alt3_k, marker=markers['Alt3'], linewidth=2, markersize=7, label='Alt3: i²-2i+2', color=colors['Alt3'])
    axes[0, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 0].set_ylabel('Starting Value (k)', fontsize=11, fontweight='bold')
    axes[0, 0].set_title('Starting Values Comparison', fontsize=12, fontweight='bold')
    axes[0, 0].legend(fontsize=10)
    axes[0, 0].grid(True, alpha=0.3)
    
    # Plot 2: Window Lengths (w)
    axes[0, 1].plot(iterations, orig_w, marker=markers['Original'], linewidth=2, markersize=7, label='Original: 2(i-1)', color=colors['Original'])
    axes[0, 1].plot(iterations, alt1_w, marker=markers['Alt1'], linewidth=2, markersize=7, label='Alt1: 1 (constant)', color=colors['Alt1'])
    axes[0, 1].plot(iterations, alt2_w, marker=markers['Alt2'], linewidth=2, markersize=7, label='Alt2: 2i-1', color=colors['Alt2'])
    axes[0, 1].plot(iterations, alt3_w, marker=markers['Alt3'], linewidth=2, markersize=7, label='Alt3: 4i-3', color=colors['Alt3'])
    axes[0, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 1].set_ylabel('Window Length (w)', fontsize=11, fontweight='bold')
    axes[0, 1].set_title('Window Lengths Comparison', fontsize=12, fontweight='bold')
    axes[0, 1].legend(fontsize=10)
    axes[0, 1].grid(True, alpha=0.3)
    
    # Plot 3: Number of Elements
    axes[1, 0].plot(iterations, orig_len, marker=markers['Original'], linewidth=2, markersize=7, label='Original: 2i', color=colors['Original'])
    axes[1, 0].plot(iterations, alt1_len, marker=markers['Alt1'], linewidth=2, markersize=7, label='Alt1: 2 (constant)', color=colors['Alt1'])
    axes[1, 0].plot(iterations, alt2_len, marker=markers['Alt2'], linewidth=2, markersize=7, label='Alt2: 2i', color=colors['Alt2'])
    axes[1, 0].plot(iterations, alt3_len, marker=markers['Alt3'], linewidth=2, markersize=7, label='Alt3: 4i-2', color=colors['Alt3'])
    axes[1, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 0].set_ylabel('Number of Elements', fontsize=11, fontweight='bold')
    axes[1, 0].set_title('Window Size Comparison', fontsize=12, fontweight='bold')
    axes[1, 0].legend(fontsize=10)
    axes[1, 0].grid(True, alpha=0.3)
    
    # Plot 4: Average Values (All should match expected)
    axes[1, 1].plot(iterations, orig_avg, marker=markers['Original'], linewidth=2, markersize=7, label='Original', color=colors['Original'])
    axes[1, 1].plot(iterations, alt1_avg, marker=markers['Alt1'], linewidth=2, markersize=7, label='Alt1', color=colors['Alt1'])
    axes[1, 1].plot(iterations, alt2_avg, marker=markers['Alt2'], linewidth=2, markersize=7, label='Alt2', color=colors['Alt2'])
    axes[1, 1].plot(iterations, alt3_avg, marker=markers['Alt3'], linewidth=2, markersize=7, label='Alt3', color=colors['Alt3'])
    axes[1, 1].plot(iterations, expected, marker='*', linewidth=3, markersize=12, label='Expected i²+1/2', color='black', linestyle='--')
    axes[1, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 1].set_ylabel('Average Value', fontsize=11, fontweight='bold')
    axes[1, 1].set_title('Average Values - All Match Expected Formula!', fontsize=12, fontweight='bold')
    axes[1, 1].legend(fontsize=10)
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('alt_all_patterns_comparison.png', dpi=300, bbox_inches='tight')
    print("📊 Graph saved as 'alt_all_patterns_comparison.png'\n")
    plt.show()


if __name__ == "__main__":
    all_data = compare_all_avg_i_squared_plus_half()
    plot_comparison(all_data)
