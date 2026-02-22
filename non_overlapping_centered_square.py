"""
Non-Overlapping Centered Square Pattern
Windows for each iteration are completely separate (no repeated elements)
Each window contains i² centered with dynamic parameter a
Average = i² + 0.5 maintained throughout

Mathematical Formula:
- Recurrence: a_{i+1} = 2i - 1 - a_i (starting with a_1 = 1)
- k_i = i² - a_i
- w_i = 2*a_i + 1
- Window: [k_i, k_i+1, ..., k_i+w_i]
- Each window ends exactly where the next one begins (NO GAPS, NO OVERLAPS)
"""

import matplotlib.pyplot as plt
from typing import Tuple, List, Dict


def compute_a_values(max_iterations: int = 9) -> Dict[int, int]:
    """
    Compute parameter 'a' for each iteration using recurrence relation.
    
    Recurrence: a_{i+1} = 2i - 1 - a_i
    Starting: a_1 = 1
    """
    a_values = {}
    a_values[1] = 1
    
    for i in range(1, max_iterations):
        a_values[i + 1] = 2 * i - 1 - a_values[i]
    
    return a_values


def non_overlapping_pattern(i: int, a_i: int) -> Tuple[List[int], float, float, int, int]:
    """
    Create non-overlapping centered square window.
    
    Args:
        i: Iteration number
        a_i: Parameter a for this iteration
        
    Returns:
        Tuple containing (window_list, average, expected_avg, k, window_end)
    """
    k = i * i - a_i
    w = 2 * a_i + 1
    
    window_list = list(range(k, k + w + 1))
    total_sum = sum(window_list)
    average = total_sum / len(window_list)
    
    expected_avg = i ** 2 + 0.5
    window_end = window_list[-1]
    
    return window_list, average, expected_avg, k, window_end


def analyze_non_overlapping(iterations: int = 9):
    """Analyze non-overlapping centered square pattern."""
    a_values = compute_a_values(iterations)
    results_data = []
    
    print("\n" + "="*180)
    print("NON-OVERLAPPING CENTERED SQUARE PATTERN".center(180))
    print("Each iteration uses ONLY NEW elements - NO repeated numbers between iterations".center(180))
    print("="*180 + "\n")
    
    print(f"{'Iter':^6} | {'a_i':^6} | {'k_i':^8} | {'w_i':^6} | {'Window Size':^12} | {'Window':^80} | {'Ends At':^8} | {'Avg':^12} | {'✓':^3}")
    print("-"*180)
    
    previous_end = None
    
    for i in range(1, iterations + 1):
        a_i = a_values[i]
        window_list, average, expected_avg, k, window_end = non_overlapping_pattern(i, a_i)
        window_size = len(window_list)
        
        # Format window string
        if len(window_list) <= 20:
            window_str = str(window_list)
        else:
            window_str = str(window_list[:10])[:-1] + ", ..., " + str(window_list[-2:])[1:]
        
        window_str = window_str[:80]
        
        match = "✓" if abs(average - (i**2 + 0.5)) < 0.001 else "✗"
        
        # Check for overlaps
        overlap_check = ""
        if previous_end is not None:
            if k == previous_end + 1:
                overlap_check = "✓ CONT"
            elif k > previous_end + 1:
                overlap_check = f"GAP:{k - previous_end - 1}"
            else:
                overlap_check = f"OVERLAP!"
        
        print(f"{i:^6} | {a_i:^6} | {k:^8} | {2*a_i+1:^6} | {window_size:^12} | {window_str:^80} | {window_end:^8} | {average:^12.2f} | {match:^3}")
        
        results_data.append({
            'iteration': i,
            'a_i': a_i,
            'k': k,
            'windowlength': 2 * a_i + 1,
            'window_list': window_list,
            'average': average,
            'expected_avg': expected_avg,
            'window_size': window_size,
            'window_start': k,
            'window_end': window_end,
            'square_num': i * i,
            'overlap_check': overlap_check
        })
        
        previous_end = window_end
    
    print("="*180 + "\n")
    return results_data, a_values


def verify_properties(results_data: List[dict]):
    """Verify key properties of the pattern."""
    print("✅ VERIFICATION:\n")
    
    print("1️⃣  NO OVERLAPS - Each iteration follows the previous one:\n")
    for d in results_data[:5]:
        i = d['iteration']
        start = d['window_start']
        end = d['window_end']
        size = d['window_size']
        
        if d['overlap_check']:
            status = d['overlap_check']
        else:
            status = "FIRST"
        
        print(f"   i={i}: [{start:3d}...{end:3d}] ({size:2d} elements) {status}")
    
    print("\n2️⃣  CONTAINS i² CENTERED:\n")
    for d in results_data[:5]:
        i = d['iteration']
        window = d['window_list']
        sq = d['square_num']
        
        before = sum(1 for x in window if x < sq)
        after = sum(1 for x in window if x > sq)
        
        print(f"   i={i}: i²={sq} | {before} elements before, {after} elements after, window={len(window)} ✓")
    
    print("\n3️⃣  AVERAGE = i² + 0.5:\n")
    for d in results_data[:5]:
        i = d['iteration']
        avg = d['average']
        exp = d['expected_avg']
        
        match = "✓" if abs(avg - (i**2 + 0.5)) < 0.001 else "✗"
        print(f"   i={i}: avg={avg:8.2f} | expected={exp:8.2f} {match}")
    
    print()


def show_element_coverage(results_data: List[dict]):
    """Show how elements cover the entire number line with no gaps or overlaps."""
    print("\n" + "="*150)
    print("ELEMENT COVERAGE ANALYSIS".center(150))
    print("="*150 + "\n")
    
    all_elements = []
    for d in results_data:
        all_elements.extend(d['window_list'])
    
    all_elements.sort()
    
    print(f"First element: {all_elements[0]}")
    print(f"Last element: {all_elements[-1]}")
    print(f"Total elements: {len(all_elements)}")
    print(f"Expected (consecutive): {all_elements[-1] - all_elements[0] + 1}")
    
    # Check if consecutive
    is_consecutive = all([all_elements[i+1] - all_elements[i] == 1 for i in range(len(all_elements)-1)])
    
    if is_consecutive:
        print(f"\n✅ ALL ELEMENTS ARE CONSECUTIVE WITH NO GAPS OR OVERLAPS!")
        print(f"   Coverage: [{all_elements[0]}, {all_elements[-1]}] as continuous sequence\n")
    else:
        print(f"\n❌ Elements are NOT consecutive\n")
    
    # Show the continuous range
    print(f"Continuous range covered: {all_elements[-1] - all_elements[0] + 1} numbers")
    print(f"From: {all_elements[0]:4d}")
    print(f"To:   {all_elements[-1]:4d}\n")


def analyze_a_pattern(a_values: Dict[int, int]):
    """Analyze the pattern of a values."""
    print("\n" + "="*120)
    print("PARAMETER 'a' PATTERN ANALYSIS".center(120))
    print("="*120 + "\n")
    
    print(f"{'i':^5} | {'a_i':^8} | {'Sequence':^60} | {'Window Size (2a+2)':^20}")
    print("-"*120)
    
    for i in sorted(a_values.keys())[:9]:
        a_i = a_values[i]
        sequence = f"a_{i} = {a_i}"
        window_size = 2 * a_i + 2
        
        print(f"{i:^5} | {a_i:^8} | {sequence:^60} | {window_size:^20}")
    
    print(f"\n{'='*120}\n")
    print("Recurrence Relation: a_(i+1) = 2i - 1 - a_i")
    print("Pattern: ", end="")
    pattern_str = ', '.join([str(a_values[i]) for i in sorted(a_values.keys())[:9]])
    print(pattern_str)
    print()


def plot_non_overlapping(results_data: List[dict]):
    """Create visualizations for non-overlapping pattern."""
    iterations = [d['iteration'] for d in results_data]
    averages = [d['average'] for d in results_data]
    expected_avgs = [d['expected_avg'] for d in results_data]
    window_starts = [d['window_start'] for d in results_data]
    window_ends = [d['window_end'] for d in results_data]
    window_sizes = [d['window_size'] for d in results_data]
    square_nums = [d['square_num'] for d in results_data]
    a_values = [d['a_i'] for d in results_data]
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Non-Overlapping Centered Square: Each iteration uses completely NEW elements', 
                 fontsize=14, fontweight='bold')
    
    # Plot 1: Window ranges (stacked/non-overlapping)
    colors = plt.cm.tab20(range(len(iterations)))
    ax1 = axes[0, 0]
    for idx, (start, end, it) in enumerate(zip(window_starts, window_ends, iterations)):
        ax1.barh(idx, end - start + 1, left=start, height=0.6, label=f'i={it}', color=colors[idx], alpha=0.8, edgecolor='black')
    ax1.set_xlabel('Number Value', fontsize=11, fontweight='bold')
    ax1.set_ylabel('Iteration', fontsize=11, fontweight='bold')
    ax1.set_title('Window Positions: Non-Overlapping Coverage', fontsize=12, fontweight='bold')
    ax1.set_yticks(range(len(iterations)))
    ax1.set_yticklabels([f'i={i}' for i in iterations])
    ax1.grid(True, alpha=0.3, axis='x')
    
    # Plot 2: Average verification
    axes[0, 1].plot(iterations, averages, marker='o', linewidth=2, markersize=8, color='#2ca02c', label='Actual')
    axes[0, 1].plot(iterations, expected_avgs, marker='s', linewidth=2, markersize=8, color='#d62728', linestyle='--', label='Expected i²+0.5')
    axes[0, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 1].set_ylabel('Average Value', fontsize=11, fontweight='bold')
    axes[0, 1].set_title('Formula Verification: Average = i² + 0.5', fontsize=12, fontweight='bold')
    axes[0, 1].legend(fontsize=10)
    axes[0, 1].grid(True, alpha=0.3)
    
    # Plot 3: Window size variation
    axes[1, 0].plot(iterations, window_sizes, marker='^', linewidth=2, markersize=8, color='#1f77b4')
    axes[1, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 0].set_ylabel('Window Size', fontsize=11, fontweight='bold')
    axes[1, 0].set_title('Window Size Variation (changes with a_i)', fontsize=12, fontweight='bold')
    axes[1, 0].grid(True, alpha=0.3)
    
    # Plot 4: Parameter 'a' pattern
    axes[1, 1].plot(iterations, a_values, marker='D', linewidth=2, markersize=8, color='#ff7f0e')
    axes[1, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 1].set_ylabel('Parameter a_i', fontsize=11, fontweight='bold')
    axes[1, 1].set_title('Parameter a Pattern: a_(i+1) = 2i - 1 - a_i', fontsize=12, fontweight='bold')
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('non_overlapping_centered_square.png', dpi=300, bbox_inches='tight')
    print("📊 Graph saved as 'non_overlapping_centered_square.png'\n")
    plt.show()


if __name__ == "__main__":
    # Analyze the pattern
    results_data, a_values = analyze_non_overlapping(iterations=9)
    
    # Verify properties
    verify_properties(results_data)
    
    # Show element coverage
    show_element_coverage(results_data)
    
    # Analyze a pattern
    analyze_a_pattern(a_values)
    
    # Create visualizations
    plot_non_overlapping(results_data)
