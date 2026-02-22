import matplotlib.pyplot as plt
from typing import Tuple, List


def windowsum(k: int, windowlength: int) -> Tuple[List[int], float, float, float, float, float]:
    """
    Generate a window of consecutive integers and calculate various statistical values.
    
    Args:
        k: Starting value for the range
        windowlength: Length of the window
        
    Returns:
        Tuple containing (window_list, total_sum, average, window_average, third_average, last_divided_by_2)
    """
    if k <= 0 or windowlength < 0:
        return [], 0, 0, 0, 0, 0

    result = list(range(k, (k + windowlength) + 2))
    total_sum = sum(result)
    average = total_sum / len(result)
    third_average = total_sum / 3.0
    last_div_2 = result[-1] / 2.0
    
    if windowlength == 0:
        window_average = 0
    else:
        window_average = total_sum / windowlength
    
    return result, total_sum, average, window_average, third_average, last_div_2


def print_results(iterations: int = 9):
    """Print formatted results for all iterations."""
    results_data = []
    
    print("\n" + "="*110)
    print(f"{'WINDOW SUM ANALYSIS'.center(110)}")
    print("="*110 + "\n")
    
    print(f"{'Iter':^6} | {'Window List':^40} | {'Total Sum':^12} | {'Average':^12} | {'Window Avg':^12} | {'Third Avg':^12} | {'Last/2':^10}")
    print("-"*110)
    
    for i in range(1, iterations + 1):
        window_list, total_sum, average, window_avg, third_avg, last_div2 = windowsum(i*(i-1)+1, 2*(i-1))
        
        # Format window list for display
        window_str = str(window_list)[:40]
        
        print(f"{i:^6} | {window_str:^40} | {total_sum:^12.0f} | {average:^12.2f} | {window_avg:^12.2f} | {third_avg:^12.2f} | {last_div2:^10.2f}")
        
        results_data.append({
            'iteration': i,
            'window_list': window_list,
            'total_sum': total_sum,
            'average': average,
            'window_avg': window_avg,
            'third_avg': third_avg,
            'last_div2': last_div2
        })
    
    print("="*110 + "\n")
    return results_data


def plot_analysis(results_data: List[dict]):
    """Create visualizations of the analysis."""
    iterations = [d['iteration'] for d in results_data]
    totals = [d['total_sum'] for d in results_data]
    averages = [d['average'] for d in results_data]
    window_avgs = [d['window_avg'] for d in results_data]
    third_avgs = [d['third_avg'] for d in results_data]
    
    # Expected average values (i^2 + 0.5)
    expected_avgs = [i**2 + 0.5 for i in iterations]
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Window Sum Analysis - Multiple Metrics', fontsize=16, fontweight='bold')
    
    # Plot 1: Total Sum Growth
    axes[0, 0].plot(iterations, totals, marker='o', linewidth=2, markersize=8, color='#1f77b4')
    axes[0, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 0].set_ylabel('Total Sum', fontsize=11, fontweight='bold')
    axes[0, 0].set_title('Total Sum Growth (S = 3 × Third Average)', fontsize=12, fontweight='bold')
    axes[0, 0].grid(True, alpha=0.3)
    
    # Plot 2: Average vs Expected (i^2 + 0.5)
    axes[0, 1].plot(iterations, averages, marker='o', label='Actual Average', linewidth=2, markersize=8, color='#ff7f0e')
    axes[0, 1].plot(iterations, expected_avgs, marker='s', label='Expected (i² + 0.5)', linewidth=2, markersize=8, color='#2ca02c', linestyle='--')
    axes[0, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[0, 1].set_ylabel('Average Value', fontsize=11, fontweight='bold')
    axes[0, 1].set_title('Average Comparison: Actual vs Expected Formula', fontsize=12, fontweight='bold')
    axes[0, 1].legend(fontsize=10)
    axes[0, 1].grid(True, alpha=0.3)
    
    # Plot 3: Multiple Averages Comparison
    axes[1, 0].plot(iterations, averages, marker='o', label='Average', linewidth=2, markersize=8)
    axes[1, 0].plot(iterations, window_avgs, marker='s', label='Window Average', linewidth=2, markersize=8)
    axes[1, 0].plot(iterations, third_avgs, marker='^', label='Third Average', linewidth=2, markersize=8)
    axes[1, 0].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 0].set_ylabel('Average Value', fontsize=11, fontweight='bold')
    axes[1, 0].set_title('All Averages Comparison', fontsize=12, fontweight='bold')
    axes[1, 0].legend(fontsize=10)
    axes[1, 0].grid(True, alpha=0.3)
    
    # Plot 4: Verification - Sum divisibility
    third_avg_check = [avg * 3 for avg in third_avgs]
    axes[1, 1].bar([i - 0.2 for i in iterations], totals, width=0.4, label='Total Sum', alpha=0.8)
    axes[1, 1].bar([i + 0.2 for i in iterations], third_avg_check, width=0.4, label='3 × Third Average', alpha=0.8)
    axes[1, 1].set_xlabel('Iteration (i)', fontsize=11, fontweight='bold')
    axes[1, 1].set_ylabel('Value', fontsize=11, fontweight='bold')
    axes[1, 1].set_title('Verification: Total Sum = 3 × Third Average', fontsize=12, fontweight='bold')
    axes[1, 1].legend(fontsize=10)
    axes[1, 1].grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig('window_sum_analysis.png', dpi=300, bbox_inches='tight')
    print("📊 Graph saved as 'window_sum_analysis.png'\n")
    plt.show()


if __name__ == "__main__":
    # Print formatted results
    results_data = print_results(iterations=9)
    
    # Generate visualizations
    plot_analysis(results_data)
