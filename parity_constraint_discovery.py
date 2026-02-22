"""
PARITY CONSTRAINT DISCOVERY
============================

For average = X + 0.5, we need: k + (k+w) = 2X + 1

Key insight:
- 2X is ALWAYS EVEN (it's 2 times something)
- 2X + 1 is ALWAYS ODD (even + 1 = odd)
- Therefore: k + (k+w) = ODD

This means the FIRST and LAST endpoints must have DIFFERENT PARITIES!
- One must be EVEN
- One must be ODD

This is a fundamental constraint on the endpoints.
"""

def analyze_parity_constraint(X):
    """Analyze parity constraint for a given center X"""
    target_sum = 2 * X + 1
    
    print(f"\n{'='*70}")
    print(f"CENTER X = {X}")
    print(f"Target: k + (k+w) = 2({X}) + 1 = {target_sum}")
    print(f"Parity of target: {'ODD' if target_sum % 2 == 1 else 'EVEN'}")
    print(f"{'='*70}")
    print()
    
    # Find all valid (k, w) pairs where sum equals target_sum
    valid_pairs = []
    for k in range(-50, 51):
        # Calculate w from equation: k + (k+w) = target_sum
        # So: k + w = target_sum - k
        # So: w = target_sum - 2k
        w = target_sum - 2*k
        
        if w >= 0:  # w must be non-negative
            last = k + w
            first_parity = "EVEN" if k % 2 == 0 else "ODD"
            last_parity = "EVEN" if last % 2 == 0 else "ODD"
            same_parity = (first_parity == last_parity)
            
            if k >= -10 and k <= 10:  # Show some examples
                valid_pairs.append({
                    'k': k,
                    'w': w,
                    'last': last,
                    'first_parity': first_parity,
                    'last_parity': last_parity,
                    'sum': k + last,
                    'sum_parity': 'ODD' if (k + last) % 2 == 1 else 'EVEN'
                })
    
    if valid_pairs:
        print(f"{'k':<6} {'w':<6} {'Last':<6} {'First Par':<12} {'Last Par':<12} {'Sum':<6} {'Sum Par':<8} {'Different?':<12}")
        print("-" * 70)
        
        different_parity_count = 0
        same_parity_count = 0
        
        for pair in valid_pairs:
            different = pair['first_parity'] != pair['last_parity']
            if different:
                different_parity_count += 1
            else:
                same_parity_count += 1
                
            marker = "✓" if different else "✗"
            print(f"{pair['k']:<6} {pair['w']:<6} {pair['last']:<6} {pair['first_parity']:<12} {pair['last_parity']:<12} {pair['sum']:<6} {pair['sum_parity']:<8} {marker:<12}")
    
    print()
    print("✓ = Different parities (one even, one odd) — REQUIRED for avg = X + 0.5")
    print("✗ = Same parities (both even or both odd) — IMPOSSIBLE for avg = X + 0.5")
    print()


# Test multiple centers
print("\n" + "█"*70)
print("PARITY CONSTRAINT ANALYSIS: k + (k+w) = 2X + 1")
print("█"*70)

test_centers = [0, 1, 2, 5, 9, 16, 100]

for X in test_centers:
    analyze_parity_constraint(X)


# Let's prove this mathematically
print("\n" + "█"*70)
print("MATHEMATICAL PROOF: Why Endpoints Must Have Different Parities")
print("█"*70)

print("""
THE UNIVERSAL CONDITION: k + (k+w) = 2X + 1

PROOF:
------

1. The right-hand side:
   2X + 1 = 2X + 1
   
   Since 2X is EVEN (multiple of 2):
   2X ≡ 0 (mod 2)
   
   Therefore:
   2X + 1 ≡ 0 + 1 ≡ 1 (mod 2)
   
   Conclusion: 2X + 1 is ALWAYS ODD

2. The left-hand side:
   k + (k+w) is the sum of FIRST and LAST endpoints
   
   This must equal 2X + 1 (which is ODD)
   
   Therefore:
   k + (k+w) ≡ 1 (mod 2)
   
   This means their sum is ODD

3. When is a sum of two integers ODD?
   - even + even = even ✗
   - odd + odd = even ✗
   - even + odd = odd ✓
   - odd + even = odd ✓
   
   Conclusion: For sum to be ODD, the two numbers must have DIFFERENT parities!

4. Final Result:
   FIRST endpoint (k) and LAST endpoint (k+w) must have DIFFERENT PARITIES
   - One is EVEN
   - One is ODD
   
   This is a NECESSARY CONDITION for average = X + 0.5

QED.
""")


# Verify with specific examples
print("\n" + "█"*70)
print("VERIFICATION: Examples Showing Parity Requirement")
print("█"*70)

examples = [
    (0, 1, "X=0, avg=0.5"),
    (5, 10, "X=7, avg=7.5"),
    (0, 15, "X=7, avg=7.5"),
    (100, 101, "X=100, avg=100.5"),
    (-5, 11, "X=3, avg=3.5"),
    (0, 0, "X=0, avg=0"),  # This should NOT work
    (2, 4, "Undefined"),   # This should NOT work
]

print(f"\n{'Window':<15} {'First Par':<12} {'Last Par':<12} {'All Valid?':<12} {'Notes':<25}")
print("-" * 70)

for first, last, note in examples:
    window = f"[{first}..{last}]"
    first_parity = "EVEN" if first % 2 == 0 else "ODD"
    last_parity = "EVEN" if last % 2 == 0 else "ODD"
    different_parity = first_parity != last_parity
    
    sum_val = first + last
    is_odd_sum = sum_val % 2 == 1
    
    # Check if sum is of form 2X + 1
    if is_odd_sum:
        X = (sum_val - 1) // 2
        avg = X + 0.5
        valid = "✓ YES"
    else:
        valid = "✗ NO"
        avg = "N/A"
    
    marker = "✓" if different_parity else "✗"
    print(f"{window:<15} {first_parity:<12} {last_parity:<12} {marker:<12} {note:<25}")


# Show the constraint graphically
print("\n" + "█"*70)
print("CONSTRAINT VISUALIZATION: All Valid Windows for X=5 (avg=5.5)")
print("█"*70)

X = 5
target_sum = 2 * X + 1
print(f"\nNeed: k + (k+w) = {target_sum} (ODD)")
print(f"This requires: FIRST and LAST have DIFFERENT parities\n")

print(f"{'Window':<20} {'First':<8} {'Last':<8} {'Sum':<6} {'Parities':<20} {'Valid?':<8}")
print("-" * 70)

for k in range(-10, 11):
    w = target_sum - 2*k
    if w >= 0:
        last = k + w
        first_parity = "Even" if k % 2 == 0 else "Odd"
        last_parity = "Even" if last % 2 == 0 else "Odd"
        sum_val = k + last
        diff_parity = first_parity != last_parity
        
        window_str = f"[{k}..{last}]"
        parity_str = f"{first_parity} + {last_parity}"
        marker = "✓" if diff_parity else "✗"
        
        print(f"{window_str:<20} {k:<8} {last:<8} {sum_val:<6} {parity_str:<20} {marker:<8}")


# The deep insight
print("\n" + "█"*70)
print("THE DEEP INSIGHT")
print("█"*70)

print("""
The +0.5 in the average comes from the ODD requirement!

Parity Analysis:
================

For ANY window of consecutive integers [k, k+1, ..., k+w]:
- Average = (first + last) / 2 = (k + (k+w)) / 2

For average to have a FRACTIONAL PART of 0.5:
- The numerator (first + last) must be ODD
- When you divide an ODD number by 2, you get X.5 (half-integer)
- When you divide an EVEN number by 2, you get an integer

Therefore:
- To get average = X + 0.5 (with fractional part 0.5)
- The sum of endpoints must be ODD
- Which means endpoints must have DIFFERENT PARITIES

This is the REASON we get +0.5!

The +0.5 is not about the specific value X—it's about the PARITY OF ENDPOINTS.

KEY REALIZATION:
================

The 0.5 comes from: k + (k+w) = 2X + 1 (which is ODD)

When you divide 2X + 1 by 2:
  (2X + 1) / 2 = X + 1/2 = X + 0.5

The 1/2 (which is 0.5) comes from the "+1" in "2X + 1"
The "+1" ensures the right side is ODD
The ODD requirement comes from the PARITY CONSTRAINT ON ENDPOINTS

Everything connects:
  Different Endpoint Parities → ODD Sum → Divide by 2 → 0.5 Fractional Part

This is the mathematical elegance of the universal principle!
""")
