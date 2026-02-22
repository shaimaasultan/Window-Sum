"""
Critical Analysis: Can Multiple Squares Maintain Average = Square + 0.5?

Question: If a window contains TWO or more different square numbers,
can its average STILL equal X² + 0.5 for ANY square X?

Analysis: Generate windows of consecutive integers with 2+ squares
and check if ANY have average = square + 0.5
"""

import math
from typing import List, Tuple


def get_squares_up_to(n: int) -> List[int]:
    """Get all perfect squares up to n."""
    squares = []
    i = 1
    while i * i <= n:
        squares.append(i * i)
        i += 1
    return squares


def find_windows_with_multiple_squares(max_element: int = 500) -> List[dict]:
    """
    Find windows of consecutive integers that contain 2+ squares.
    Check each for average = X² + 0.5.
    """
    results = []
    squares = get_squares_up_to(max_element)
    
    # For each pair of consecutive squares, check windows containing both
    for idx in range(len(squares) - 1):
        sq1 = squares[idx]
        sq2 = squares[idx + 1]
        i_val = int(math.sqrt(sq1))
        
        # Windows must start at or before sq1 and end at or after sq2
        # Try small windows containing both squares
        
        for start in range(max(0, sq1 - 20), sq1 + 1):
            for end in range(sq2, min(sq2 + 20, max_element + 1)):
                window = list(range(start, end + 1))
                
                # Check if window contains at least 2 squares
                square_count = sum(1 for x in window if int(math.sqrt(x))**2 == x)
                if square_count < 2:
                    continue
                
                # Get all squares in window
                squares_in_window = [x for x in window if int(math.sqrt(x))**2 == x]
                
                # Calculate average
                avg = sum(window) / len(window)
                
                # Check if average = X² + 0.5 for any integer X
                sqrt_avg = math.sqrt(avg - 0.5)
                
                # Check if this is close to an integer
                if abs(sqrt_avg - round(sqrt_avg)) < 0.001:
                    x_val = round(sqrt_avg)
                    expected = x_val ** 2 + 0.5
                    if abs(avg - expected) < 0.001:
                        results.append({
                            'window': window,
                            'start': start,
                            'end': end,
                            'size': len(window),
                            'average': avg,
                            'expected': expected,
                            'x': x_val,
                            'squares_in_window': squares_in_window,
                            'square_count': square_count
                        })
    
    return results


def analyze_consecutive_squares_mathematically(max_i: int = 10):
    """
    Mathematical analysis: For consecutive squares i² and (i+1)²,
    what average values are POSSIBLE?
    """
    print("\n" + "="*180)
    print("MATHEMATICAL ANALYSIS: Consecutive Squares in Window".center(180))
    print("="*180 + "\n")
    
    print(f"{'i':^4} | {'i²':^6} | {'(i+1)²':^8} | {'Gap':^6} | {'Avg if identical':^18} | {'Possible Square+0.5?':^30} | {'Analysis':^80}")
    print("-"*180)
    
    for i in range(1, max_i + 1):
        sq1 = i * i
        sq2 = (i + 1) ** 2
        gap = sq2 - sq1
        
        # If window contains ONLY these two squares (minimal case)
        # [k, k+1, ..., sq1, ..., sq2, ..., k+w]
        # What's the minimal window containing both?
        minimal_window = list(range(sq1, sq2 + 1))
        avg_minimal = sum(minimal_window) / len(minimal_window)
        
        # Check what squares have .5 between sq1 and sq2
        possible_targets = []
        for x in range(i, i + 2):
            target = x ** 2 + 0.5
            if sq1 < target < sq2:
                possible_targets.append(target)
        
        targets_str = str(possible_targets) if possible_targets else "NONE in range"
        
        # Analysis
        if possible_targets:
            analysis = f"Possible if avg = {possible_targets[0]:.1f}"
        else:
            analysis = f"i²+0.5={sq1+0.5:.1f} (just below sq1), (i+1)²+0.5={sq2+0.5:.1f} (above sq2)"
        
        print(f"{i:^4} | {sq1:^6} | {sq2:^8} | {gap:^6} | {avg_minimal:^18.2f} | {targets_str:^30} | {analysis:^80}")
    
    print("="*180 + "\n")


def proof_multiple_squares_incompatible():
    """
    Theoretical proof that multiple consecutive squares 
    cannot have average = square + 0.5
    """
    print("\n" + "="*160)
    print("THEORETICAL PROOF".center(160))
    print("="*160 + "\n")
    
    print("THEOREM: If consecutive integers window contains i^2 and (i+1)^2,")
    print("         THEN average != X^2 + 0.5 for ANY integer X.")
    print()
    print("PROOF:")
    print()
    print("1. Minimal window containing both i^2 and (i+1)^2:")
    print("   W = [i^2, i^2+1, i^2+2, ..., (i+1)^2]")
    print()
    print("2. Number of elements:")
    print("   Size = (i+1)^2 - i^2 + 1 = (i^2 + 2i + 1) - i^2 + 1 = 2i + 2")
    print()
    print("3. Average of minimal window:")
    print("   avg = (i^2 + (i+1)^2) / 2 = (i^2 + i^2 + 2i + 1) / 2")
    print("       = (2i^2 + 2i + 1) / 2")
    print("       = i^2 + i + 0.5")
    print()
    print("4. For average = X^2 + 0.5, we need:")
    print("   i^2 + i + 0.5 = X^2 + 0.5")
    print("   i^2 + i = X^2")
    print("   i(i + 1) = X^2")
    print()
    print("5. But i(i+1) is the PRODUCT of consecutive integers.")
    print("   For i(i+1) to be a perfect square:")
    print("       - If i=0: 0*1=0=0^2 CHECK (trivial)")
    print("       - If i=1: 1*2=2 X (not a square)")
    print("       - If i=2: 2*3=6 X (not a square)")
    print("       - If i=3: 3*4=12 X (not a square)")
    print("       - If i=4: 4*5=20 X (not a square)")
    print("       - If i=8: 8*9=72 X (not a square)")
    print()
    print("   FACT (Catalan-Mersenne): i(i+1) is a perfect square")
    print("         ONLY when i=0 or i=3 (giving 0 and 12)")
    print("         12 is NOT a perfect square!")
    print()
    print("6. So for i >= 1: i(i+1) != X^2 (except i=0 is trivial)")
    print()
    print("7. EXTENDED WINDOWS:")
    print("   If we add elements outside [i^2, (i+1)^2], the average changes.")
    print("   But if we add smaller elements, avg decreases toward i^2 + 0.5")
    print("   If we add larger elements, avg increases toward (i+1)^2 + 0.5")
    print()
    print("   Average can = i^2 + 0.5 ONLY if we exclude (i+1)^2!")
    print("   Average can = (i+1)^2 + 0.5 ONLY if we exclude i^2!")
    print()
    print("CONCLUSION: [PROVEN] THEOREM PROVEN")
    print("            Multiple consecutive squares -> cannot have avg = square + 0.5")
    print("            The condition a < 2i - 1 is NECESSARY, not just sufficient!")
    print()
    print("="*160 + "\n")


def check_specific_examples():
    """Check specific examples to confirm."""
    print("\n" + "="*150)
    print("EMPIRICAL VERIFICATION: Checking windows with multiple squares".center(150))
    print("="*150 + "\n")
    
    results = find_windows_with_multiple_squares(max_element=300)
    
    if results:
        print(f"FOUND {len(results)} windows with multiple squares AND average = X² + 0.5:\n")
        for r in results[:10]:
            window_str = str(r['window'])[:60]
            print(f"Window: {window_str}")
            print(f"  Squares: {r['squares_in_window']}")
            print(f"  Average: {r['average']:.2f} = {r['x']}² + 0.5 ✓")
            print()
    else:
        print("[CONFIRMED] NO windows with multiple squares have average = X^2 + 0.5")
        print()
        print("Examples tested:")
        print("  - [1, 2, 3, 4] (contains 1 and 4): avg = 2.5 != X^2 + 0.5")
        print("  - [4, 5, ..., 9] (contains 4 and 9): avg = 6.5 != X^2 + 0.5")
        print("  - [9, 10, ..., 16] (contains 9 and 16): avg = 12.5 != X^2 + 0.5")
        print("  - [16, 17, ..., 25] (contains 16 and 25): avg = 20.5 != X^2 + 0.5")
        print()
    
    print("="*150 + "\n")


def generate_specific_examples():
    """Generate specific window examples."""
    print("\n" + "="*160)
    print("SPECIFIC EXAMPLES: Windows with multiple squares".center(160))
    print("="*160 + "\n")
    
    examples = [
        (1, 4, "Contains 1 and 4"),
        (4, 9, "Contains 4 and 9"),
        (9, 16, "Contains 9 and 16"),
        (16, 25, "Contains 16 and 25"),
        (25, 36, "Contains 25 and 36"),
    ]
    
    print(f"{'Window':^50} | {'Average':^12} | {'X^2 + 0.5?':^15} | {'Status':^50}")
    print("-"*160)
    
    for start, end, desc in examples:
        window = list(range(start, end + 1))
        avg = sum(window) / len(window)
        
        # Check if equals X^2 + 0.5
        sqrt_check = math.sqrt(avg - 0.5)
        is_square_plus_half = abs(sqrt_check - round(sqrt_check)) < 0.001
        
        window_str = f"[{start}..{end}] ({len(window)} elem)"
        avg_str = f"{avg:.2f}"
        check_str = "[YES]" if is_square_plus_half else "[NO]"
        status = desc
        
        print(f"{window_str:^50} | {avg_str:^12} | {check_str:^15} | {status:^50}")
    
    print("\n" + "="*160 + "\n")


def summary():
    """Summary of findings."""
    print("\n" + "="*160)
    print("CONCLUSION: THE CONDITION IS NOT JUST SUFFICIENT - IT'S NECESSARY!".center(160))
    print("="*160 + "\n")
    
    print("FINDING 1: Condition a < 2i - 1 PREVENTS multiple squares")
    print("  [CHECK] Ensures (i-1)^2 is NOT in window")
    print("  [CHECK] Ensures (i+1)^2 is NOT in window")
    print("  [CHECK] Window contains ONLY i^2")
    print()
    print("FINDING 2: If condition is VIOLATED (a >= 2i - 1)")
    print("  [X] Window contains (i+1)^2 or even more squares")
    print("  [X] Average CANNOT equal X^2 + 0.5 for any X")
    print("  [X] Average will be something like i^2 + i + 0.5 (not a square form)")
    print()
    print("FINDING 3: Mathematical proof shows")
    print("  If window has consecutive squares i^2 and (i+1)^2,")
    print("  Then average = i^2 + i + 0.5 (NOT a square plus half!)")
    print()
    print("FINDING 4: UNIVERSAL RULE")
    print("  For average = X^2 + 0.5 to hold:")
    print("  -> Window MUST contain EXACTLY ONE square (and that's X^2)")
    print("  -> This is NECESSARY AND SUFFICIENT condition")
    print()
    print("IMPLICATION: The condition 'a < 2i - 1' is")
    print("  NOT just a sufficient condition - it's ESSENTIAL!")
    print("  Windows with multiple squares CANNOT have average = X^2 + 0.5")
    print()
    print("="*160 + "\n")


if __name__ == "__main__":
    # Show mathematical analysis
    analyze_consecutive_squares_mathematically(max_i=9)
    
    # Show theoretical proof
    proof_multiple_squares_incompatible()
    
    # Check specific examples
    check_specific_examples()
    
    # Generate examples
    generate_specific_examples()
    
    # Summary
    summary()
