"""
Centered Square Pattern: Boundary Analysis
Explores the condition for having ONLY ONE square number in the window
vs. having multiple square numbers while maintaining average = i² + 0.5

Mathematical Question:
If we start from ANY square number i² with ANY value of a,
we get average = i² + 0.5, but WHEN do we have TWO or more squares in the same list?

Analysis:
For window [i² - a, ..., i² + a + 1]:
- NO smaller square (i-1)² if: i² - a > (i-1)²  →  a < 2i - 1
- NO larger square (i+1)² if: i² + a + 1 < (i+1)²  →  a < 2i

CRITICAL CONDITION: a < 2i - 1 ensures only ONE square (i²) in the window
"""

import matplotlib.pyplot as plt
from typing import Tuple, List, Dict


def count_squares_in_window(start: int, end: int) -> Tuple[List[int], int]:
    """
    Count how many perfect squares are in range [start, end].
    
    Returns: (list of squares, count)
    """
    squares = []
    i = 1
    while i * i <= end:
        if i * i >= start:
            squares.append(i * i)
        i += 1
    return squares, len(squares)


def analyze_square_boundary(max_i: int = 9, max_a: int = 15):
    """
    Analyze when we have single vs multiple squares in window.
    """
    results = []
    
    print("\n" + "="*200)
    print("BOUNDARY ANALYSIS: Condition for Single vs Multiple Squares in Window".center(200))
    print("="*200 + "\n")
    
    print(f"{'i':^4} | {'a':^4} | {'Condition':^15} | {'Window':^60} | {'Squares in Window':^25} | {'Avg':^10} | {'Single?':^8}")
    print("-"*200)
    
    for i in range(1, max_i + 1):
        critical_a = 2 * i - 1
        
        for a in range(0, max_a + 1):
            square_num = i * i
            k = square_num - a
            w = 2 * a + 1
            
            window_list = list(range(k, k + w + 1))
            squares_in_window, square_count = count_squares_in_window(k, k + w)
            
            window_avg = sum(window_list) / len(window_list)
            expected_avg = i ** 2 + 0.5
            
            # Check condition
            if a < critical_a:
                condition = f"✓ a<{critical_a}"
                single = "✓ YES"
            elif a == critical_a:
                condition = f"⚠ a={critical_a}"
                single = "BOUNDARY"
            else:
                condition = f"✗ a≥{critical_a}"
                single = "✗ NO"
            
            # Format window
            if len(window_list) <= 12:
                window_str = str(window_list)[:55]
            else:
                window_str = f"[{k}..{k+w}] ({len(window_list)} elem)"
            
            squares_str = str(squares_in_window)[:22]
            avg_str = f"{window_avg:.2f}"
            
            # Print only if a <= 10 or at boundary
            if a <= 10:
                print(f"{i:^4} | {a:^4} | {condition:^15} | {window_str:^60} | {squares_str:^25} | {avg_str:^10} | {single:^8}")
    
    print("="*200 + "\n")


def detailed_boundary_analysis(max_i: int = 9):
    """Show detailed analysis of the critical boundary."""
    print("\n" + "="*160)
    print("CRITICAL BOUNDARY: a = 2i - 1".center(160))
    print("="*160 + "\n")
    
    print(f"{'i':^4} | {'Critical a (2i-1)':^20} | {'Window at Boundary':^90} | {'Squares in Window':^25}")
    print("-"*160)
    
    for i in range(1, 10):
        critical_a = 2 * i - 1
        square_num = i * i
        k = square_num - critical_a
        w = 2 * critical_a + 1
        
        window_list = list(range(k, k + w + 1))
        squares_in_window, square_count = count_squares_in_window(k, k + w)
        
        # Check if next square is at boundary
        next_square = (i + 1) ** 2
        if next_square in window_list or next_square == k + w + 1:
            boundary_note = f"Next square ({next_square}) at EDGE"
        else:
            boundary_note = ""
        
        if len(window_list) <= 25:
            window_str = str(window_list)[:85]
        else:
            window_str = f"[{k}...{k+w}]"
        
        squares_str = str(squares_in_window)
        
        print(f"{i:^4} | {critical_a:^20} | {window_str:^90} | {squares_str:^25}")
    
    print("="*160 + "\n")


def show_single_square_ranges(max_i: int = 9):
    """Show the valid range of a values for single square only."""
    print("\n" + "="*140)
    print("VALID RANGES FOR SINGLE SQUARE ONLY".center(140))
    print("="*140 + "\n")
    
    print(f"{'i':^4} | {'i²':^6} | {'Max Valid a':^15} | {'Max Window Size':^20} | {'Range for Single Square':^80}")
    print("-"*140)
    
    for i in range(1, max_i + 1):
        square_num = i * i
        max_a = 2 * i - 2  # a < 2i - 1, so max_a = 2i - 2
        max_window_size = 2 * max_a + 2
        
        k = square_num - max_a
        end = square_num + max_a + 1
        
        range_str = f"[{k}, {end}]"
        
        print(f"{i:^4} | {square_num:^6} | {max_a:^15} | {max_window_size:^20} | {range_str:^80}")
    
    print("\n" + "="*140 + "\n")


def compare_at_boundaries(max_i: int = 6):
    """Compare windows at the critical boundaries."""
    print("\n" + "="*180)
    print("COMPARISON AT CRITICAL BOUNDARIES".center(180))
    print("="*180 + "\n")
    
    for i in range(1, max_i + 1):
        critical_a = 2 * i - 1
        square_num = i * i
        
        print(f"\n{'─'*180}")
        print(f"i = {i} (i² = {square_num}), Critical a = {critical_a}")
        print(f"{'─'*180}\n")
        
        # Show ranges
        a_values = [critical_a - 1, critical_a, critical_a + 1]
        
        print(f"{'a':^6} | {'Condition':^20} | {'Window':^90} | {'Squares':^35} | {'Count':^6}")
        print(f"{'-'*180}")
        
        for a in a_values:
            k = square_num - a
            w = 2 * a + 1
            window_list = list(range(k, k + w + 1))
            squares_in_window, square_count = count_squares_in_window(k, k + w)
            
            if a < critical_a:
                condition = "✓ SINGLE"
            elif a == critical_a:
                condition = "⚠ BOUNDARY"
            else:
                condition = "✗ MULTIPLE"
            
            window_str = str(window_list)[:85]
            squares_str = str(squares_in_window)[:32]
            
            print(f"{a:^6} | {condition:^20} | {window_str:^90} | {squares_str:^35} | {square_count:^6}")
    
    print(f"\n{'='*180}\n")


def mathematical_proof():
    """Show the mathematical derivation."""
    print("\n" + "="*150)
    print("MATHEMATICAL DERIVATION".center(150))
    print("="*150 + "\n")
    
    print("For window: [i² - a, ..., i² + a + 1]")
    print()
    print("To have NO square number smaller than i²:")
    print("  i² - a > (i-1)²")
    print("  i² - a > i² - 2i + 1")
    print("  -a > -2i + 1")
    print("  a < 2i - 1")
    print()
    print("To have NO square number larger than i²:")
    print("  i² + a + 1 < (i+1)²")
    print("  i² + a + 1 < i² + 2i + 1")
    print("  a < 2i")
    print()
    print("CRITICAL CONDITION: a < 2i - 1")
    print()
    print("This ensures:")
    print("  ✓ No (i-1)² in window (condition 1)")
    print("  ✓ No (i+1)² in window (condition 2, which is automatically satisfied)")
    print("  ✓ Only i² present in window")
    print("  ✓ Average = i² + 0.5 (maintained)")
    print()
    print("Maximum a for single square: a_max = 2i - 2")
    print("Maximum window size: 2(2i-2) + 2 = 4i - 2 elements")
    print()
    print("="*150 + "\n")


def plot_boundary_analysis(max_i: int = 9):
    """Create visualization of the boundary condition."""
    # Prepare data
    iterations = list(range(1, max_i + 1))
    critical_a_values = [2 * i - 1 for i in iterations]
    max_a_for_single = [2 * i - 2 for i in iterations]
    max_window_sizes = [2 * a + 2 for a in max_a_for_single]
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Boundary Analysis: Single vs Multiple Squares in Window', fontsize=14, fontweight='bold')
    
    # Plot 1: Critical A values
    axes[0, 0].plot(iterations, critical_a_values, marker='o', linewidth=2, markersize=8, color='#d62728', label='Critical a = 2i-1')
    axes[0, 0].plot(iterations, max_a_for_single, marker='s', linewidth=2, markersize=8, color='#2ca02c', linestyle='--', label='Max a for single square = 2i-2')
    axes[0, 0].fill_between(iterations, 0, max_a_for_single, alpha=0.2, color='#2ca02c', label='Valid range for single square')
    axes[0, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 0].set_ylabel('Parameter a', fontsize=11, fontweight='bold')
    axes[0, 0].set_title('Critical Boundaries: a < 2i - 1 ensures single square', fontsize=12, fontweight='bold')
    axes[0, 0].legend(fontsize=10)
    axes[0, 0].grid(True, alpha=0.3)
    
    # Plot 2: Maximum window sizes for single square
    axes[0, 1].plot(iterations, max_window_sizes, marker='^', linewidth=2, markersize=8, color='#1f77b4')
    axes[0, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 1].set_ylabel('Max Window Size', fontsize=11, fontweight='bold')
    axes[0, 1].set_title('Maximum Window Size = 4i - 2 (for single square only)', fontsize=12, fontweight='bold')
    axes[0, 1].grid(True, alpha=0.3)
    
    # Plot 3: Ratio comparison
    ratios = [max_a_for_single[i] / iterations[i] for i in range(len(iterations))]
    axes[1, 0].plot(iterations, ratios, marker='D', linewidth=2, markersize=8, color='#ff7f0e')
    axes[1, 0].axhline(y=2, color='red', linestyle='--', label='Ratio = 2 (approaches)')
    axes[1, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 0].set_ylabel('Ratio: max_a / i', fontsize=11, fontweight='bold')
    axes[1, 0].set_title('Ratio Convergence: (2i-2)/i → 2 as i→∞', fontsize=12, fontweight='bold')
    axes[1, 0].legend(fontsize=10)
    axes[1, 0].grid(True, alpha=0.3)
    
    # Plot 4: Window size relative to i²
    square_nums = [i ** 2 for i in iterations]
    size_ratios = [max_window_sizes[i] / square_nums[i] for i in range(len(iterations))]
    axes[1, 1].plot(iterations, size_ratios, marker='s', linewidth=2, markersize=8, color='#9467bd')
    axes[1, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 1].set_ylabel('Ratio: max_window_size / i²', fontsize=11, fontweight='bold')
    axes[1, 1].set_title('Window Size Relative to i²: (4i-2)/i² → 0 as i→∞', fontsize=12, fontweight='bold')
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('boundary_analysis_single_square.png', dpi=300, bbox_inches='tight')
    print("📊 Graph saved as 'boundary_analysis_single_square.png'\n")
    plt.show()


if __name__ == "__main__":
    # Show mathematical proof
    mathematical_proof()
    
    # Analyze the boundary
    analyze_square_boundary(max_i=9, max_a=12)
    
    # Detailed boundary analysis
    detailed_boundary_analysis(max_i=9)
    
    # Show single square ranges
    show_single_square_ranges(max_i=9)
    
    # Compare at boundaries
    compare_at_boundaries(max_i=6)
    
    # Create visualizations
    plot_boundary_analysis(max_i=9)
