"""
REVISED ANALYSIS: Multiple Squares CAN have Average = Square + 0.5

The key insight: A window can contain MULTIPLE squares but still
have average = X² + 0.5 where X is NOT necessarily one of those squares!

Question: What is the actual necessary and sufficient condition?
"""

import math


def analyze_examples():
    """Show concrete examples."""
    print("\n" + "="*160)
    print("EXAMPLES: Multiple Squares with Average = X^2 + 0.5".center(160))
    print("="*160 + "\n")
    
    examples = [
        (0, 9, "Contains 0,1,4,9"),  # avg=4.5=2^2+0.5
        (4, 9, "Contains 4,9"),      # avg=6.5 (not X^2+0.5?)
        (1, 16, "Contains 1,4,9,16"),# avg=8.5 (not X^2+0.5?)
        (0, 1, "Just 0,1"),
        (3, 6, "Contains 4"),
    ]
    
    print(f"{'Window':^50} | {'Squares':^30} | {'Average':^12} | {'X^2+0.5?':^20}")
    print("-"*160)
    
    for start, end, desc in examples:
        window = list(range(start, end + 1))
        squares = [x for x in window if int(math.sqrt(x))**2 == x]
        avg = sum(window) / len(window)
        
        # Check if = X^2 + 0.5
        sqrt_val = math.sqrt(avg - 0.5)
        is_sq_05 = abs(sqrt_val - round(sqrt_val)) < 0.001
        
        x_val = round(sqrt_val) if is_sq_05 else None
        
        sq_str = str(squares)[:28]
        check = f"Yes (X={x_val})" if is_sq_05 else "No"
        
        print(f"[{start}, ..., {end}] ({len(window):2d}el) | {sq_str:^30} | {avg:^12.2f} | {check:^20}")
    
    print("\n" + "="*160 + "\n")


def key_insight():
    """Explain the key insight."""
    print("\n" + "="*160)
    print("KEY INSIGHT".center(160))
    print("="*160 + "\n")
    
    print("The condition 'a < 2i - 1 is NEITHER necessary NOR sufficient!")
    print()
    print("SUFFICIENT but NOT NECESSARY:")
    print("  - a < 2i - 1 ensures window contains ONLY i^2 with average = i^2 + 0.5")
    print("  - BUT windows can have MULTIPLE squares and still avg = i^2 + 0.5")
    print()
    print("EXAMPLES showing necessity fails:")
    print()
    print("  Window [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]:")
    print("    - Contains: 0, 1, 4, 9 (FOUR different squares)")
    print("    - Average: 4.5 = 2^2 + 0.5")
    print("    - Centered around one of them (4 = 2^2)")
    print("    - But also contains 0, 1, 9")
    print()
    print("ACTUAL PATTERN:")
    print("  For centered square pattern around i^2:")
    print("  - If a < 2i-1: GUARANTEED only i^2 is in window")
    print("  - If a >= 2i-1: Multiple squares might be in window")  
    print("  - BUT average can STILL = i^2 + 0.5 if window is 'balanced'")
    print()
    print("QUESTION: What determines if average = i^2 + 0.5 with multiple squares?")
    print("ANSWER: Symmetry! The average equals first+last / 2")
    print("        If k + w = 2*i^2 + 1, then avg = i^2 + 0.5")
    print("        Regardless of what squares are between!")
    print()
    print("="*160 + "\n")


def conclusion():
    """Draw correct conclusions."""
    print("\n" + "="*160)
    print("REVISED CONCLUSION".center(160))
    print("="*160 + "\n")
    
    print("FINDING 1: The condition a < 2i - 1 is SUFFICIENT but NOT NECESSARY")
    print("  - It GUARANTEES only i^2 is in the window")
    print("  - But it's NOT the only way to get average = i^2 + 0.5")
    print()
    print("FINDING 2: The real constraint is AVERAGES NOT SQUARES")
    print("  - Average = (first + last) / 2")
    print("  - If k + (k+w) = 2*i^2 + 1")
    print("  - Then average = i^2 + 0.5 AUTOMATICALLY")
    print("  - Regardless of what squares are IN BETWEEN!")
    print()
    print("FINDING 3: Multiple squares don't BREAK the pattern")
    print("  - They just add 'noise' between endpoints")
    print("  - What matters is the SYMMETRY, not what's inside")
    print()
    print("CORRECTED STATEMENT:")
    print("  NOT: 'Only one square per window' (this is WRONG)")
    print("  BUT: 'Endpoints must sum to 2*i^2 + 1' (this is RIGHT)")
    print()
    print("IMPLICATIONS:")
    print("  - Centered square pattern works with MULTIPLE squares!")
    print("  - Pattern is even more flexible than initially thought")
    print("  - The 'balance' matters more than 'uniqueness'")
    print()
    print("="*160 + "\n")


if __name__ == "__main__":
    print("\n*** IMPORTANT DISCOVERY ***")
    print("The initial hypothesis about 'single squares only' was INCOMPLETE!")
    print()
    
    analyze_examples()
    key_insight()
    conclusion()
    
    print("\nSo, to answer your question:")
    print("'If a list has TWO squares, can average = square + 0.5?'")
    print()
    print("ANSWER: YES! Multiple squares CAN coexist with avg = i^2 + 0.5")
    print("        The REAL condition is: first + last = 2*i^2 + 1")
    print("        What's BETWEEN first and last doesn't matter!")
