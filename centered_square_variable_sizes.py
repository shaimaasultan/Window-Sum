"""
Centered Square Pattern with Variable Window Sizes
Explores windows containing i² with different sizes (4, 6, 8, 10+)
All maintain average = i² + 0.5

Mathematical Analysis:
For symmetric centered pattern: k = i² - a, w = 2a + 1
- a=1: 4 elements (2 before, 1 i², 1 after)
- a=2: 6 elements (2 before, 1 i², 3 after)
- a=3: 8 elements (3 before, 1 i², 4 after)
- a=4: 10 elements (4 before, 1 i², 5 after)
- a=5: 12 elements (5 before, 1 i², 6 after)
"""

import matplotlib.pyplot as plt
from typing import Tuple, List


def centered_square_variable(i: int, a: int) -> Tuple[List[int], float, float, int]:
    """
    Create centered square window with a elements before i².
    
    Args:
        i: Iteration number
        a: Number of elements before i²
        
    Returns:
        Tuple containing (window_list, average, expected_avg, window_size)
    """
    k = i * i - a
    w = 2 * a + 1
    
    window_list = list(range(k, k + w + 1))
    total_sum = sum(window_list)
    average = total_sum / len(window_list)
    
    expected_avg = i ** 2 + 0.5
    
    return window_list, average, expected_avg, len(window_list)


def show_all_window_sizes(max_a: int = 5, iterations: int = 6):
    """Display all window sizes from a=1 to max_a."""
    print("\n" + "="*180)
    print("CENTERED SQUARE PATTERN - VARIABLE WINDOW SIZES".center(180))
    print("="*180 + "\n")
    
    results_by_a = {}
    
    for a in range(1, max_a + 1):
        window_size = 2 * a + 2
        print(f"\n{'━'*180}")
        print(f"a = {a} | Window Size = {window_size} | Pattern: [i²-{a}, ..., i²+{a+1}]")
        print(f"{'━'*180}\n")
        
        print(f"{'Iter':^6} | {'i²':^8} | {'Window':^110} | {'Elements':^8} | {'Avg':^12} | {'Check':^7}")
        print(f"{'-'*180}")
        
        results = []
        for i in range(1, iterations + 1):
            window_list, average, expected_avg, win_size = centered_square_variable(i, a)
            square_num = i * i
            
            # Format window string
            if len(window_list) <= 15:
                window_str = str(window_list)
            else:
                window_str = str(window_list[:8])[:-1] + ", ..., " + str(window_list[-2:])[1:]
            
            window_str = window_str[:108]
            
            match = "✓" if abs(average - (i**2 + 0.5)) < 0.001 else "✗"
            
            print(f"{i:^6} | {square_num:^8} | {window_str:^110} | {win_size:^8} | {average:^12.2f} | {match:^7}")
            
            results.append({
                'iteration': i,
                'square_num': square_num,
                'window_list': window_list,
                'average': average,
                'expected_avg': expected_avg,
                'window_size': win_size,
                'elements_before': a,
                'elements_after': a + 1
            })
        
        results_by_a[a] = results
    
    print(f"\n{'━'*180}\n")
    return results_by_a


def comparison_table(results_by_a: dict, iterations: int = 6):
    """Show side-by-side comparison of all window sizes."""
    print("\n" + "="*200)
    print("SIDE-BY-SIDE COMPARISON: All Window Sizes for Same Iterations".center(200))
    print("="*200 + "\n")
    
    for i in range(1, iterations + 1):
        print(f"\n{'='*200}")
        print(f"ITERATION i = {i} (i² = {i**2}, Expected Average = {i**2 + 0.5})")
        print(f"{'='*200}\n")
        
        for a in sorted(results_by_a.keys()):
            win_size = 2 * a + 2
            results = results_by_a[a]
            if i - 1 < len(results):
                d = results[i - 1]
                window_list = d['window_list']
                average = d['average']
                
                # Format window
                if len(window_list) <= 20:
                    window_str = str(window_list)
                else:
                    window_str = str(window_list[:10])[:-1] + ", ..., " + str(window_list[-2:])[1:]
                
                match = "✓" if abs(average - (i**2 + 0.5)) < 0.001 else "✗"
                
                print(f"  Window Size {win_size:2d}: {window_str:80s} | Avg={average:8.2f} {match}")
    
    print(f"\n{'='*200}\n")


def analyze_growth_patterns(results_by_a: dict, iterations: int = 6):
    """Analyze how properties change with window size."""
    print("\n" + "="*160)
    print("GROWTH ANALYSIS: How Properties Scale with Window Size".center(160))
    print("="*160 + "\n")
    
    print(f"{'Window Size':^15} | {'Parameter a':^15} | {'Formula':^50} | {'Example (i=5)':^60}")
    print("-"*160)
    
    for a in sorted(results_by_a.keys()):
        win_size = 2 * a + 2
        results = results_by_a[a]
        if 4 < len(results):  # i=5 is at index 4
            d = results[4]
            window = d['window_list']
            avg = d['average']
            
            formula = f"k = i² - {a}, w = {2*a+1}"
            example = f"[{window[0]}, ..., {window[-1]}] avg={avg:.1f}"
            
            print(f"{win_size:^15} | {a:^15} | {formula:^50} | {example:^60}")
    
    print(f"\n{'='*160}\n")


def plot_all_window_sizes(results_by_a: dict):
    """Create comprehensive visualizations for all window sizes."""
    fig, axes = plt.subplots(2, 3, figsize=(16, 10))
    fig.suptitle('Centered Square Pattern: Variable Window Sizes (all with average = i² + 0.5)', 
                 fontsize=14, fontweight='bold')
    
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
    
    for idx, (a, results) in enumerate(sorted(results_by_a.items())):
        if idx >= 6:
            break
        
        row = idx // 3
        col = idx % 3
        ax = axes[row, col]
        
        iterations = [d['iteration'] for d in results]
        averages = [d['average'] for d in results]
        expected = [d['expected_avg'] for d in results]
        window_starts = [d['window_list'][0] for d in results]
        window_ends = [d['window_list'][-1] for d in results]
        square_nums = [d['square_num'] for d in results]
        
        win_size = 2 * a + 2
        
        # Plot window boundaries and i²
        ax.fill_between(iterations, window_starts, window_ends, alpha=0.2, color=colors[idx % len(colors)])
        ax.plot(iterations, window_starts, marker='o', label='Window start', linewidth=2, markersize=6, color=colors[idx % len(colors)])
        ax.plot(iterations, square_nums, marker='D', label='i²', linewidth=2, markersize=6, color='red', linestyle=':')
        ax.plot(iterations, window_ends, marker='s', label='Window end', linewidth=2, markersize=6, color=colors[idx % len(colors)])
        ax.plot(iterations, averages, marker='*', label='Average', linewidth=3, markersize=12, color='green', alpha=0.7)
        
        ax.set_xlabel('Iteration (i)', fontsize=10, fontweight='bold')
        ax.set_ylabel('Value', fontsize=10, fontweight='bold')
        ax.set_title(f'Window Size = {win_size} (a={a})\n[i²-{a} to i²+{a+1}]', fontsize=11, fontweight='bold')
        ax.legend(fontsize=8, loc='upper left')
        ax.grid(True, alpha=0.3)
    
    # Hide unused subplots
    for idx in range(len(results_by_a), 6):
        row = idx // 3
        col = idx % 3
        axes[row, col].set_visible(False)
    
    plt.tight_layout()
    plt.savefig('centered_square_all_sizes.png', dpi=300, bbox_inches='tight')
    print("📊 Graph saved as 'centered_square_all_sizes.png'\n")
    plt.show()


def create_summary_table(results_by_a: dict):
    """Create a summary showing key metrics for all window sizes."""
    print("\n" + "="*180)
    print("SUMMARY: Key Metrics for All Window Sizes".center(180))
    print("="*180 + "\n")
    
    print(f"{'Window':^10} | {'a':^5} | {'Formula':^45} | {'Elements':^12} | {'Before i²':^12} | {'After i²':^12} | {'Example i=5':^90}")
    print("-"*180)
    
    for a in sorted(results_by_a.keys()):
        win_size = 2 * a + 2
        results = results_by_a[a]
        if 4 < len(results):  # i=5
            d = results[4]
            window = d['window_list']
            
            formula = f"k=i²-{a}, w={2*a+1}"
            example = f"{window} (avg={d['average']:.1f})"
            
            print(f"{win_size:^10} | {a:^5} | {formula:^45} | {d['window_size']:^12} | {d['elements_before']:^12} | {d['elements_after']:^12} | {example:^90}")
    
    print(f"\n{'='*180}\n")


if __name__ == "__main__":
    # Show all window sizes
    results_by_a = show_all_window_sizes(max_a=5, iterations=6)
    
    # Comparison table
    comparison_table(results_by_a, iterations=6)
    
    # Growth analysis
    analyze_growth_patterns(results_by_a, iterations=6)
    
    # Summary
    create_summary_table(results_by_a)
    
    # Visualizations
    plot_all_window_sizes(results_by_a)
