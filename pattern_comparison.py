"""
Comprehensive Pattern Comparison
Compares all window sum patterns and their properties
"""

import matplotlib.pyplot as plt
from typing import List, Tuple
import os
import sys

# Import pattern analysis functions
sys.path.append(os.path.dirname(__file__))


def fibonacci(n: int) -> int:
    """Generate the nth Fibonacci number (1-indexed)."""
    if n <= 0:
        return 0
    if n == 1:
        return 1
    a, b = 1, 1
    for _ in range(n - 2):
        a, b = b, a + b
    return b


def compare_all_patterns(iterations: int = 9):
    """Compare all window sum patterns."""
    
    print("\n" + "="*140)
    print(f"{'COMPREHENSIVE WINDOW SUM PATTERN COMPARISON'.center(140)}")
    print("="*140 + "\n")
    
    comparison_data = {}
    
    # Pattern 1: Original (i*(i-1))
    pattern1_data = []
    print("📊 PATTERN 1: Original (k=i*(i-1), windowlength=2*(i-1))")
    print("-"*140)
    for i in range(1, iterations + 1):
        k = i * (i - 1) + 1
        windowlength = 2 * (i - 1)
        result = list(range(k, k + windowlength + 2))
        total_sum = sum(result)
        avg = total_sum / len(result) if result else 0
        pattern1_data.append({'i': i, 'windowlen': len(result), 'sum': total_sum, 'avg': avg})
        print(f"  i={i}: window_len={len(result):3d}, sum={total_sum:8.0f}, avg={avg:8.2f}, formula_check: avg={i**2 + 0.5}")
    comparison_data['Original (i²-i+1)'] = pattern1_data
    print()
    
    # Pattern 2: Linear (k=i, windowlength=i)
    pattern2_data = []
    print("📊 PATTERN 2: Linear (k=i, windowlength=i)")
    print("-"*140)
    for i in range(1, iterations + 1):
        k = i
        windowlength = i
        result = list(range(k, k + windowlength + 1))
        total_sum = sum(result)
        avg = total_sum / len(result) if result else 0
        pattern2_data.append({'i': i, 'windowlen': len(result), 'sum': total_sum, 'avg': avg})
        print(f"  i={i}: window_len={len(result):3d}, sum={total_sum:8.0f}, avg={avg:8.2f}, formula_check: avg={(3*i-1)/2:.2f}")
    comparison_data['Linear (i)'] = pattern2_data
    print()
    
    # Pattern 3: Quadratic (k=i², windowlength=i²)
    pattern3_data = []
    print("📊 PATTERN 3: Quadratic (k=i², windowlength=i²)")
    print("-"*140)
    for i in range(1, iterations + 1):
        k = i * i
        windowlength = i * i
        result = list(range(k, k + windowlength + 1))
        total_sum = sum(result)
        avg = total_sum / len(result) if result else 0
        pattern3_data.append({'i': i, 'windowlen': len(result), 'sum': total_sum, 'avg': avg})
        print(f"  i={i}: window_len={len(result):5d}, sum={total_sum:12.0f}, avg={avg:10.2f}")
    comparison_data['Quadratic (i²)'] = pattern3_data
    print()
    
    # Pattern 4: Fibonacci (k=fib(i), windowlength=i)
    pattern4_data = []
    print("📊 PATTERN 4: Fibonacci (k=Fib(i), windowlength=i)")
    print("-"*140)
    for i in range(1, iterations + 1):
        k = fibonacci(i)
        windowlength = i
        result = list(range(k, k + windowlength + 1))
        total_sum = sum(result)
        avg = total_sum / len(result) if result else 0
        pattern4_data.append({'i': i, 'windowlen': len(result), 'sum': total_sum, 'avg': avg})
        print(f"  i={i}: Fib({i})={k:6d}, window_len={len(result):3d}, sum={total_sum:10.0f}, avg={avg:8.2f}")
    comparison_data['Fibonacci (F(i))'] = pattern4_data
    print()
    
    # Pattern 5: Powers of 2 (k=2^i, windowlength=2^i)
    pattern5_data = []
    print("📊 PATTERN 5: Powers of 2 (k=2^i, windowlength=2^i)")
    print("-"*140)
    for i in range(1, iterations + 1):
        k = 2 ** i
        windowlength = 2 ** i
        result = list(range(k, k + windowlength + 1))
        total_sum = sum(result)
        avg = total_sum / len(result) if result else 0
        pattern5_data.append({'i': i, 'windowlen': len(result), 'sum': total_sum, 'avg': avg})
        print(f"  i={i}: 2^{i}={k:6d}, window_len={len(result):5d}, sum={total_sum:15.0f}, avg={avg:12.2f}")
    comparison_data['Powers of 2 (2^i)'] = pattern5_data
    print()
    
    return comparison_data


def plot_comparison(comparison_data: dict):
    """Create comparative visualizations."""
    
    iterations = list(range(1, 10))
    
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('Window Sum Patterns Comparison', fontsize=18, fontweight='bold')
    
    # Plot 1: Window Lengths
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
    ax = axes[0, 0]
    for (pattern_name, data), color in zip(comparison_data.items(), colors):
        window_lens = [d['windowlen'] for d in data]
        ax.plot(iterations, window_lens, marker='o', linewidth=2, markersize=6, label=pattern_name, color=color)
    ax.set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    ax.set_ylabel('Window Length', fontsize=11, fontweight='bold')
    ax.set_title('Window Lengths Comparison', fontsize=12, fontweight='bold')
    ax.legend(fontsize=9)
    ax.grid(True, alpha=0.3)
    
    # Plot 2: Total Sums (Log Scale)
    ax = axes[0, 1]
    for (pattern_name, data), color in zip(comparison_data.items(), colors):
        sums = [d['sum'] for d in data]
        ax.semilogy(iterations, sums, marker='s', linewidth=2, markersize=6, label=pattern_name, color=color)
    ax.set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    ax.set_ylabel('Total Sum (log scale)', fontsize=11, fontweight='bold')
    ax.set_title('Total Sums Comparison (Exponential Scale)', fontsize=12, fontweight='bold')
    ax.legend(fontsize=9)
    ax.grid(True, alpha=0.3, which='both')
    
    # Plot 3: Average Values
    ax = axes[1, 0]
    for (pattern_name, data), color in zip(comparison_data.items(), colors):
        avgs = [d['avg'] for d in data]
        ax.plot(iterations, avgs, marker='^', linewidth=2, markersize=6, label=pattern_name, color=color)
    ax.set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    ax.set_ylabel('Average Value', fontsize=11, fontweight='bold')
    ax.set_title('Average Values Comparison', fontsize=12, fontweight='bold')
    ax.legend(fontsize=9)
    ax.grid(True, alpha=0.3)
    
    # Plot 4: Growth Rate (Sum/Window Length)
    ax = axes[1, 1]
    for (pattern_name, data), color in zip(comparison_data.items(), colors):
        growth_rates = [d['sum'] / d['windowlen'] for d in data]
        ax.semilogy(iterations, growth_rates, marker='D', linewidth=2, markersize=6, label=pattern_name, color=color)
    ax.set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    ax.set_ylabel('Sum/WindowLen (log scale)', fontsize=11, fontweight='bold')
    ax.set_title('Growth Rate per Element', fontsize=12, fontweight='bold')
    ax.legend(fontsize=9)
    ax.grid(True, alpha=0.3, which='both')
    
    plt.tight_layout()
    plt.savefig('patterns_comparison.png', dpi=300, bbox_inches='tight')
    print("📊 Graph saved as 'patterns_comparison.png'\n")
    plt.show()


def print_summary():
    """Print summary of all patterns."""
    print("\n" + "="*140)
    print(f"{'PATTERNS SUMMARY'.center(140)}")
    print("="*140 + "\n")
    
    patterns = [
        {
            'name': 'Original Pattern',
            'formula': 'k = i*(i-1) + 1, windowlength = 2*(i-1)',
            'avg_formula': 'i² + 0.5',
            'sum_property': 'sum = 3 × (sum/3)',
            'growth': 'Quadratic (polynomial)',
            'use_case': 'Baseline mathematical pattern'
        },
        {
            'name': 'Linear Pattern',
            'formula': 'k = i, windowlength = i',
            'avg_formula': '(3i-1)/2',
            'sum_property': 'Sum grows as i(3i-1)/2',
            'growth': 'Quadratic (polynomial)',
            'use_case': 'Simple sequential windows'
        },
        {
            'name': 'Quadratic Pattern',
            'formula': 'k = i², windowlength = i²',
            'avg_formula': '(i² + (2i²-1))/2',
            'sum_property': 'Sum grows as O(i⁵)',
            'growth': 'Super-polynomial (quintic)',
            'use_case': 'Rapidly expanding windows'
        },
        {
            'name': 'Fibonacci Pattern',
            'formula': 'k = Fib(i), windowlength = i',
            'avg_formula': '(Fib(i) + Fib(i)+i)/2',
            'sum_property': 'Sum grows as O(φⁱ) where φ≈1.618',
            'growth': 'Exponential (golden ratio)',
            'use_case': 'Natural growth sequences'
        },
        {
            'name': 'Powers of 2 Pattern',
            'formula': 'k = 2^i, windowlength = 2^i',
            'avg_formula': '(2^i + 2^(i+1))/2',
            'sum_property': 'Sum grows as O(4^i)',
            'growth': 'Hyper-exponential',
            'use_case': 'Binary/computational patterns'
        }
    ]
    
    for i, p in enumerate(patterns, 1):
        print(f"{i}. {p['name'].upper()}")
        print(f"   Formula: {p['formula']}")
        print(f"   Average Formula: {p['avg_formula']}")
        print(f"   Sum Property: {p['sum_property']}")
        print(f"   Growth Rate: {p['growth']}")
        print(f"   Use Case: {p['use_case']}")
        print()
    
    print("="*140)
    print("\n✨ KEY INSIGHTS:\n")
    print("• All patterns follow predictable mathematical relationships")
    print("• Growth rates range from polynomial to hyper-exponential")
    print("• Each pattern reveals different mathematical properties")
    print("• Fibonacci pattern shows golden ratio convergence")
    print("• Powers of 2 pattern shows binary scaling characteristics")
    print("\n" + "="*140 + "\n")


if __name__ == "__main__":
    print_summary()
    comparison_data = compare_all_patterns(iterations=9)
    plot_comparison(comparison_data)
