"""
Powers of 2 Pattern Window Sum Analysis
Starting value: 2^i
Pattern explores windows starting at powers of 2
"""

import matplotlib.pyplot as plt
from typing import Tuple, List


def power_of_2_windowsum(k: int, windowlength: int) -> Tuple[List[int], float, float, float, float]:
    """
    Generate a window of consecutive integers with POWER OF 2 starting pattern.
    
    Args:
        k: Starting value for the range (k = 2^i)
        windowlength: Length of the window (windowlength = 2^i)
        
    Returns:
        Tuple containing (window_list, total_sum, average, bits_in_largest, binary_growth)
    """
    if k <= 0 or windowlength < 0:
        return [], 0, 0, 0, 0

    result = list(range(k, k + windowlength + 1))
    total_sum = sum(result)
    average = total_sum / len(result) if result else 0
    
    # Number of bits needed for largest element
    max_element = result[-1] if result else 0
    bits_needed = max_element.bit_length()
    
    # Binary growth rate
    binary_growth = 2  # Each iteration, power of 2 doubles
    
    return result, total_sum, average, bits_needed, binary_growth


def analyze_power_of_2_pattern(iterations: int = 9):
    """Analyze and print powers of 2 pattern results."""
    results_data = []
    
    print("\n" + "="*130)
    print(f"{'POWERS OF 2 PATTERN WINDOW SUM ANALYSIS (k=2^i, windowlength=2^i)'.center(130)}")
    print("="*130 + "\n")
    
    print(f"{'Iter':^6} | {'2^i':^15} | {'Window Len':^12} | {'First':^12} | {'Last':^15} | {'Total Sum':^15} | {'Average':^12} | {'Bits':^8}")
    print("-"*130)
    
    for i in range(1, iterations + 1):
        k = 2 ** i
        windowlength = 2 ** i
        window_list, total_sum, average, bits_needed, binary_growth = power_of_2_windowsum(k, windowlength)
        
        first = window_list[0] if window_list else 0
        last = window_list[-1] if window_list else 0
        
        print(f"{i:^6} | {k:^15} | {windowlength:^12} | {first:^12} | {last:^15} | {total_sum:^15.0f} | {average:^12.2f} | {bits_needed:^8}")
        
        results_data.append({
            'iteration': i,
            'power_value': 2 ** i,
            'start_value': k,
            'window_length': windowlength,
            'first_element': first,
            'last_element': last,
            'window_list': window_list,
            'total_sum': total_sum,
            'average': average,
            'bits_needed': bits_needed,
            'window_count': len(window_list)
        })
    
    print("="*130 + "\n")
    
    # Mathematical analysis
    print("📊 MATHEMATICAL PROPERTIES DISCOVERED:\n")
    print("1. EXPONENTIAL PATTERN (Powers of 2)")
    for d in results_data[:6]:
        i = d['iteration']
        power = d['power_value']
        actual_start = d['start_value']
        print(f"   i={i}: 2^{i}={power} | Starting at {actual_start}")
    
    print("\n2. WINDOW SIZE & FIRST/LAST ELEMENTS")
    for d in results_data[:5]:
        i = d['iteration']
        first = d['first_element']
        last = d['last_element']
        wcount = d['window_count']
        print(f"   i={i}: Window[{first}...{last}] = {wcount} elements (2^{i}+1)")
    
    print("\n3. BINARY REPRESENTATION")
    for d in results_data[:6]:
        i = d['iteration']
        last = d['last_element']
        bits = d['bits_needed']
        print(f"   i={i}: Last element={last} requires {bits} bits in binary")
    
    print("\n4. AVERAGE & SUM RELATIONSHIP")
    for d in results_data[:5]:
        i = d['iteration']
        avg = d['average']
        total = d['total_sum']
        first = d['first_element']
        last = d['last_element']
        expected_avg = (first + last) / 2
        print(f"   i={i}: avg={avg:.2f}, (first+last)/2=({first}+{last})/2={expected_avg:.2f}, sum={total:.0f}")
    
    print()
    return results_data


def plot_power_of_2_analysis(results_data: List[dict]):
    """Create visualizations for powers of 2 pattern."""
    iterations = [d['iteration'] for d in results_data]
    power_values = [d['power_value'] for d in results_data]
    start_values = [d['start_value'] for d in results_data]
    totals = [d['total_sum'] for d in results_data]
    averages = [d['average'] for d in results_data]
    bits = [d['bits_needed'] for d in results_data]
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Powers of 2 Pattern Window Sum Analysis (k=2^i, windowlength=2^i)', fontsize=16, fontweight='bold')
    
    # Plot 1: Power Values Growth (Exponential)
    axes[0, 0].plot(iterations, power_values, marker='o', linewidth=2, markersize=8, color='#ff7f0e')
    axes[0, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 0].set_ylabel('2^i Value', fontsize=11, fontweight='bold')
    axes[0, 0].set_title('Starting Values: 2^i (Exponential Growth)', fontsize=12, fontweight='bold')
    axes[0, 0].grid(True, alpha=0.3)
    
    # Plot 2: Total Sum Growth (Hyper-exponential)
    axes[0, 1].semilogy(iterations, totals, marker='o', linewidth=2, markersize=8, color='#d62728')
    axes[0, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 1].set_ylabel('Total Sum (log scale)', fontsize=11, fontweight='bold')
    axes[0, 1].set_title('Total Sum Growth (Hyper-Exponential)', fontsize=12, fontweight='bold')
    axes[0, 1].grid(True, alpha=0.3, which='both')
    
    # Plot 3: Average Values
    axes[1, 0].semilogy(iterations, averages, marker='^', linewidth=2, markersize=8, color='#2ca02c')
    axes[1, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 0].set_ylabel('Average (log scale)', fontsize=11, fontweight='bold')
    axes[1, 0].set_title('Average Values Growth', fontsize=12, fontweight='bold')
    axes[1, 0].grid(True, alpha=0.3, which='both')
    
    # Plot 4: Bits Needed (Logarithmic)
    axes[1, 1].plot(iterations, bits, marker='D', linewidth=2, markersize=8, color='#1f77b4')
    axes[1, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 1].set_ylabel('Bits Needed', fontsize=11, fontweight='bold')
    axes[1, 1].set_title('Binary Size of Last Element', fontsize=12, fontweight='bold')
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('power_of_2_pattern_analysis.png', dpi=300, bbox_inches='tight')
    print("📊 Graph saved as 'power_of_2_pattern_analysis.png'\n")
    plt.show()


if __name__ == "__main__":
    results_data = analyze_power_of_2_pattern(iterations=9)
    plot_power_of_2_analysis(results_data)
