"""
Pattern with Square Number Centered in Window
Makes the window contain i² itself with smaller and larger elements
while maintaining average = i² + 0.5

Mathematical Formula:
- k = i² - a  (starting from a positions before i²)
- w = 2a + 1  (window spans from i²-a to i²+a+1)
- This creates 2a + 2 elements
- Average = (first + last)/2 = ((i²-a) + (i²+a+1))/2 = (2i² + 1)/2 = i² + 0.5
"""

import matplotlib.pyplot as plt
from typing import Tuple, List


def centered_square_pattern(i: int, a: int) -> Tuple[List[int], float, float, float]:
    """
    Create a window centered around i² with a elements before and a+1 after.
    
    Args:
        i: Iteration number
        a: Number of elements before i²
        
    Returns:
        Tuple containing (window_list, average, expected_avg, k_value)
    """
    k = i * i - a  # Start from i² - a
    w = 2 * a + 1  # Window length
    
    window_list = list(range(k, k + w + 1))
    total_sum = sum(window_list)
    average = total_sum / len(window_list)
    
    # Expected average: i² + 0.5
    expected_avg = i ** 2 + 0.5
    
    return window_list, average, expected_avg, k


def analyze_centered_pattern(a: int = 1, iterations: int = 9):
    """Analyze centered square pattern with parameter a."""
    results_data = []
    
    a_text = f"a = {a}"
    print("\n" + "="*150)
    print(f"{'CENTERED SQUARE PATTERN: Contains i² in window'.center(150)}")
    print(f"{'Formula: k = i² - {a}, w = {2*a + 1}, Window: [i²-{a}, ..., i²+{a+1}]'.center(150)}")
    print(f"{'Average = i² + 0.5'.center(150)}")
    print("="*150 + "\n")
    
    print(f"{'Iter':^6} | {'i²':^6} | {'k=i²-{a}':^12} | {'w={w}':^10} | {'Window contains i²':^55} | {'Elements':^8} | {'Avg':^12} | {'Expected':^12}")
    print("-"*150)
    
    for i in range(1, iterations + 1):
        window_list, average, expected_avg, k = centered_square_pattern(i, a)
        square_num = i * i
        window_str = str(window_list)[:50]
        
        # Verify i² is in the window
        contains_square = "✓ YES" if square_num in window_list else "✗ NO"
        
        # Count elements before and after i²
        before = sum(1 for x in window_list if x < square_num)
        after = sum(1 for x in window_list if x > square_num)
        
        print(f"{i:^6} | {square_num:^6} | {k:^12} | {2*a+1:^10} | {window_str:^55} | {len(window_list):^8} | {average:^12.2f} | {expected_avg:^12.2f}")
        
        results_data.append({
            'iteration': i,
            'square_num': square_num,
            'k': k,
            'windowlength': 2*a + 1,
            'window_list': window_list,
            'average': average,
            'expected_avg': expected_avg,
            'window_count': len(window_list),
            'contains_square': contains_square,
            'elements_before': before,
            'elements_after': after
        })
    
    print("="*150 + "\n")
    
    # Verification
    print("✅ PROPERTIES VERIFICATION:\n")
    for i, d in enumerate(results_data[:5], 1):
        iter_num = d['iteration']
        sq = d['square_num']
        window = d['window_list']
        avg = d['average']
        exp = d['expected_avg']
        before = d['elements_before']
        after = d['elements_after']
        
        has_square = "✓" if sq in window else "✗"
        match = "✓" if abs(avg - (iter_num**2 + 0.5)) < 0.001 else "✗"
        
        print(f"   i={iter_num}:")
        print(f"      Contains i²={sq}? {has_square}")
        print(f"      Elements smaller: {before} | Elements larger: {after}")
        print(f"      Average={avg:8.2f} | Expected={exp:8.2f} {match}\n")
    
    return results_data


def compare_all_a_values(iterations: int = 9):
    """Compare different a values (0, 1, 2) for the same pattern."""
    print("\n" + "="*160)
    print("COMPARISON: Different values of 'a' (elements before i²)".center(160))
    print("="*160 + "\n")
    
    for a in range(0, 3):
        print(f"\n{'─'*160}")
        print(f"a = {a}: Window from [i²-{a} to i²+{a+1}], {2*a+2} elements total\n")
        
        print(f"{'i':^4} | {'i²':^6} | {'k':^10} | {'Window':^80} | {'Contains i²?':^14} | {'Before/After':^15}")
        print(f"{'-'*160}")
        
        for i in range(1, min(6, iterations + 1)):
            window_list, avg, exp, k = centered_square_pattern(i, a)
            sq = i * i
            window_str = str(window_list)[:75]
            
            contains = "✓ YES" if sq in window_list else "✗ NO"
            before = sum(1 for x in window_list if x < sq)
            after = sum(1 for x in window_list if x > sq)
            ba_str = f"{before}/{after}"
            
            print(f"{i:^4} | {sq:^6} | {k:^10} | {window_str:^80} | {contains:^14} | {ba_str:^15}")
    
    print(f"\n{'─'*160}\n")


def plot_centered_pattern(a: int = 1, results_data: List[dict] = None):
    """Create visualizations for centered square pattern."""
    if results_data is None:
        results_data = analyze_centered_pattern(a, iterations=9)
    
    iterations = [d['iteration'] for d in results_data]
    averages = [d['average'] for d in results_data]
    expected_avgs = [d['expected_avg'] for d in results_data]
    k_values = [d['k'] for d in results_data]
    square_nums = [d['square_num'] for d in results_data]
    window_sizes = [d['window_count'] for d in results_data]
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle(f'Centered Square Pattern: k=i²-{a}, w=2a+1 | Window contains i² with smaller/larger elements', 
                 fontsize=14, fontweight='bold')
    
    # Plot 1: Average Verification
    axes[0, 0].plot(iterations, averages, marker='o', linewidth=2, markersize=8, color='#1f77b4', label='Actual')
    axes[0, 0].plot(iterations, expected_avgs, marker='s', linewidth=2, markersize=8, color='#ff7f0e', linestyle='--', label='Expected i²+0.5')
    axes[0, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 0].set_ylabel('Average Value', fontsize=11, fontweight='bold')
    axes[0, 0].set_title('Formula Verification: Average = i² + 0.5', fontsize=12, fontweight='bold')
    axes[0, 0].legend(fontsize=10)
    axes[0, 0].grid(True, alpha=0.3)
    
    # Plot 2: Window positions relative to i²
    axes[0, 1].plot(iterations, k_values, marker='o', linewidth=2, markersize=8, color='#2ca02c', label=f'Window Start (k=i²-{a})')
    axes[0, 1].plot(iterations, square_nums, marker='D', linewidth=2, markersize=8, color='#d62728', label='i²', linestyle=':')
    axes[0, 1].plot(iterations, [sq + a + 1 for sq in square_nums], marker='s', linewidth=2, markersize=8, color='#9467bd', label=f'Window End (i²+{a+1})')
    axes[0, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 1].set_ylabel('Value', fontsize=11, fontweight='bold')
    axes[0, 1].set_title(f'Window Position: Contains i² with {a} elements before', fontsize=12, fontweight='bold')
    axes[0, 1].legend(fontsize=9)
    axes[0, 1].grid(True, alpha=0.3)
    
    # Plot 3: Window size growth
    axes[1, 0].plot(iterations, window_sizes, marker='^', linewidth=2, markersize=8, color='#8c564b')
    axes[1, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 0].set_ylabel('Window Size (elements)', fontsize=11, fontweight='bold')
    axes[1, 0].set_title(f'Window Size = 2a+2 = {2*a+2} (constant)', fontsize=12, fontweight='bold')
    axes[1, 0].grid(True, alpha=0.3)
    
    # Plot 4: Distance from i²
    before_count = [d['elements_before'] for d in results_data]
    after_count = [d['elements_after'] for d in results_data]
    width = 0.35
    axes[1, 1].bar([i - width/2 for i in iterations], before_count, width, label=f'Elements < i² ({a})', alpha=0.8)
    axes[1, 1].bar([i + width/2 for i in iterations], after_count, width, label=f'Elements > i² ({a+1})', alpha=0.8)
    axes[1, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 1].set_ylabel('Count', fontsize=11, fontweight='bold')
    axes[1, 1].set_title('Balance Around i²: Smaller vs Larger Elements', fontsize=12, fontweight='bold')
    axes[1, 1].legend(fontsize=10)
    axes[1, 1].grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    filename = f'centered_square_a{a}_analysis.png'
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    print(f"📊 Graph saved as '{filename}'\n")
    plt.show()


if __name__ == "__main__":
    # Show comparison of different a values
    compare_all_a_values(iterations=9)
    
    # Analyze with a=1 (window from i²-1 to i²+2)
    print("\n" + "🔍 DETAILED ANALYSIS: a=1 Pattern\n")
    results_data_a1 = analyze_centered_pattern(a=1, iterations=9)
    plot_centered_pattern(a=1, results_data=results_data_a1)
