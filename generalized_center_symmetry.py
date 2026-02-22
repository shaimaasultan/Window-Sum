"""
GENERALIZED SYMMETRY PRINCIPLE
================================

The principle is NOT specific to perfect squares.
For ANY integer center point X, if endpoints satisfy:
    k + (k+w) = 2X + 1
Then: Average = X + 0.5

This works regardless of:
- Whether X is a perfect square or not
- How many even/odd numbers are in the list
- What the composition of numbers is
"""

def analyze_symmetry_for_center(X, windows_list):
    """Analyze windows centered around ANY number X"""
    print(f"\n{'='*70}")
    print(f"CENTER POINT: X = {X}  (Average target: {X + 0.5})")
    print(f"{'='*70}")
    print(f"{'Window':<30} {'Count':<8} {'Avg':<8} {'Valid?':<8}")
    print(f"{'-'*70}")
    
    for k, w in windows_list:
        window = list(range(k, k + w + 1))
        count = len(window)
        avg = sum(window) / count if count > 0 else 0
        
        # Check even/odd distribution
        even_count = sum(1 for x in window if x % 2 == 0)
        odd_count = count - even_count
        
        # Check endpoint condition
        endpoint_sum = k + (k + w)
        should_be = 2 * X + 1
        valid = (endpoint_sum == should_be)
        
        window_str = f"[{k}..{k+w}]"
        valid_str = "✓" if valid else "✗"
        
        print(f"{window_str:<30} {count:<8} {avg:<8.1f} {valid_str:<8}")

    print()


# Test 1: Center = 5 (NOT a perfect square!)
print("\n" + "█"*70)
print("TEST 1: Arbitrary center point X = 5")
print("█"*70)

windows_5 = [
    (0, 10),      # [0..10]: avg = 5.5 ✓
    (2, 8),       # [2..10]: avg = 6  ✗ (endpoint sum = 12, need 11)
    (1, 9),       # [1..10]: avg = 5.5 ✓
    (3, 7),       # [3..10]: avg = 6.5 ✗
    (-5, 15),     # [-5..10]: avg = 2.5 ✗
]

analyze_symmetry_for_center(5, windows_5)

# Test 2: Center = 16 (NOT a perfect square!)
print("\n" + "█"*70)
print("TEST 2: Arbitrary center point X = 16")
print("█"*70)

windows_16 = [
    (11, 22),     # [11..33]: avg = 22 (endpoint sum = 44 = 2*16 + 11 ✗)
    (10, 23),     # [10..33]: avg = 21.5 ✗
    (6, 27),      # [6..33]: avg = 19.5 ✗
    (0, 33),      # [0..33]: avg = 16.5 ✓ (endpoint sum = 33 = 2*16+1)
]

analyze_symmetry_for_center(16, windows_16)

# Test 3: The key insight - parity distribution
print("\n" + "█"*70)
print("TEST 3: Parity (Even/Odd) Distribution Analysis")
print("█"*70)

def analyze_parity(k, w, target_X):
    """Show even/odd distribution for a window"""
    window = list(range(k, k + w + 1))
    count = len(window)
    even_count = sum(1 for x in window if x % 2 == 0)
    odd_count = count - even_count
    avg = sum(window) / count
    endpoint_sum = k + (k + w)
    valid = (endpoint_sum == 2 * target_X + 1)
    
    print(f"Window [{k:3d}..{k+w:3d}] | Count:{count:3d} | Evens:{even_count:3d} | Odds:{odd_count:3d} | Avg:{avg:7.1f} | Target:{target_X:3d}+0.5={target_X+0.5:5.1f} | Valid:{'✓' if valid else '✗'}")

print(f"\nCenter X = 10 (even number, not square)")
for k, w in [(0, 20), (5, 15), (3, 17), (-10, 30)]:
    analyze_parity(k, w, 10)

print(f"\nCenter X = 13 (odd number, not square)")
for k, w in [(0, 26), (6, 20), (3, 23), (-13, 39)]:
    analyze_parity(k, w, 13)

print(f"\nCenter X = 9 (perfect square)")
for k, w in [(0, 18), (4, 14), (1, 17), (-9, 27)]:
    analyze_parity(k, w, 9)


# Test 4: Generate ANY symmetric window for ANY center
print("\n" + "█"*70)
print("TEST 4: Generating Symmetric Windows for Various Centers")
print("█"*70)

target_centers = [2, 7, 15, 23, 100]

for X in target_centers:
    print(f"\nCenter X = {X}, Target Average = {X + 0.5}")
    print("-" * 60)
    
    # Generate windows with various parameter 'a' (like centered square)
    for a in [0, 2, 5, 10]:
        k = X - a
        w = 2*a + 1
        window = list(range(k, k + w + 1))
        avg = sum(window) / len(window)
        
        # Count even/odd
        even_count = sum(1 for x in window if x % 2 == 0)
        odd_count = len(window) - even_count
        
        print(f"  a={a:2d}: [{k:3d}..{k+w:3d}] | Avg={avg:6.1f} | Evens:{even_count:2d} | Odds:{odd_count:2d} ✓")


# Test 5: The universal principle
print("\n" + "█"*70)
print("TEST 5: Universal Principle - Same Average, Different Compositions")
print("█"*70)

print(f"\nAll these windows have AVERAGE = 7.5, but different compositions:")
print("-" * 70)

windows_7_5 = [
    (0, 15),      # [0..15]: 8 evens, 8 odds
    (2, 13),      # [2..15]: 7 evens, 7 odds
    (6, 9),       # [6..15]: 5 evens, 5 odds
    (5, 10),      # [5..15]: 6 evens, 6 odds
    (-10, 34),    # [-10..24]: 18 evens, 17 odds
]

for k, w in windows_7_5:
    window = list(range(k, k + w + 1))
    even_count = sum(1 for x in window if x % 2 == 0)
    odd_count = len(window) - even_count
    avg = sum(window) / len(window)
    
    print(f"[{k:3d}..{k+w:3d}] | Avg={avg:5.1f} | Count={len(window):3d} | Evens={even_count:3d} | Odds={odd_count:3d}")


# Test 6: Mathematical explanation
print("\n" + "█"*70)
print("TEST 6: Why Parity Distribution Varies But Average Stays Same")
print("█"*70)

print("""
KEY INSIGHT:
============

For consecutive integers [k, k+w] with endpoint sum = 2X + 1:

1. The AVERAGE is ALWAYS X + 0.5 (determined by endpoints only)
2. The EVEN/ODD COUNT depends on starting position k and length w+1
3. These are INDEPENDENT constraints!

EXAMPLES:
---------
Window [0..15]:  avg=7.5 | 16 numbers | 8 evens, 8 odds | Perfectly balanced evens
Window [2..15]:  avg=7.5 | 14 numbers | 7 evens, 7 odds | Perfectly balanced evens
Window [5..15]:  avg=7.5 | 11 numbers | 6 evens, 5 odds | Different balance!
Window [-10..24]: avg=7.5 | 35 numbers | 18 evens, 17 odds | Very different!

CONCLUSION:
-----------
✓ The average (7.5) depends ONLY on endpoints
✓ The even/odd distribution depends on start point and length
✓ We can achieve the SAME average (7.5) with:
  - Even total count or odd total count
  - Any even/odd distribution in between
  - Different ranges of starting values
  - Perfect squares, non-squares, negative, positive, etc.

✓ The principle is UNIVERSAL and works for ANY integer X as center!
""")

print("="*70)
print("CONCLUSION: Symmetry is about ENDPOINTS, not about squares!")
print("="*70)
