# Parity Constraint: The Heart of the +0.5
## Why Endpoint Parity Creates the Half-Integer

---

## 🎯 The Discovery

For average = X + 0.5, we need:

$$k + (k+w) = 2X + 1$$

**Key Insight:** 2X + 1 is **ALWAYS ODD**

Therefore: The sum of the **FIRST and LAST endpoints must be ODD**

**For a sum to be ODD, the two numbers must have DIFFERENT parities:**
- One must be **EVEN**
- One must be **ODD**

---

## 📐 Mathematical Proof

### Theorem
For average = X + 0.5 with consecutive integers, the first and last endpoints MUST have different parities.

### Proof

**Step 1: The Right Side is Always Odd**

$$2X + 1 = \text{EVEN} + \text{ODD} = \text{ODD}$$

Since 2X is even (multiple of 2), adding 1 makes it odd.

**Step 2: The Left Side Must Also Be Odd**

The condition is: k + (k+w) = 2X + 1

Since the right side is ODD, the left side must be ODD.

**Step 3: When is a Sum ODD?**

For two integers a and b:
- even + even = **even** ✗
- odd + odd = **even** ✗  
- even + odd = **odd** ✓
- odd + even = **odd** ✓

Therefore: For k + (k+w) to be ODD, one must be EVEN and one must be ODD.

**Step 4: Conclusion**

The first endpoint k and last endpoint (k+w) must have DIFFERENT parities.

**QED** ✓

---

## 🔢 Why This Produces the 0.5

### The Mechanism

When you divide an **ODD number by 2**, you get a **half-integer**:

$$\frac{2X + 1}{2} = \frac{2X}{2} + \frac{1}{2} = X + 0.5$$

When you divide an **EVEN number by 2**, you get an **integer**:

$$\frac{2X}{2} = X$$

### Therefore

**To get the 0.5 fractional part in the average:**

1. ✓ Endpoints must have **different parities**
2. ✓ Their sum must be **odd**: k + (k+w) = ODD
3. ✓ When divided by 2, gives **X + 0.5**

**The 0.5 comes directly from the +1 in "2X + 1"**

---

## 📊 Examples Confirming the Parity Requirement

### For X = 7 (Target Average = 7.5)

Need: k + (k+w) = 2(7) + 1 = 15 (ODD)

| Window | First | Last | Sum | First P. | Last P. | Different? | Avg |
|--------|-------|------|-----|----------|---------|-----------|-----|
| [0..15] | 0 | 15 | 15 | EVEN | ODD | ✓ YES | 7.5 |
| [2..13] | 2 | 13 | 15 | EVEN | ODD | ✓ YES | 7.5 |
| [5..10] | 5 | 10 | 15 | ODD | EVEN | ✓ YES | 7.5 |
| [7..8] | 7 | 8 | 15 | ODD | EVEN | ✓ YES | 7.5 |
| [-3..18] | -3 | 18 | 15 | ODD | EVEN | ✓ YES | 7.5 |

### All Valid Windows Have Different Endpoint Parities

**Notice:** Every valid window has one EVEN and one ODD endpoint!

### Why Index 7 Works with Centered Square

Centered square pattern: k = 7 - a, w = 2a + 1

Then: last = (7 - a) + (2a + 1) = 7 + a + 1 = 8 + a

**First endpoint:** 7 - a
- When a is even: 7 - even = ODD
- When a is odd: 7 - odd = EVEN

**Last endpoint:** 8 + a  
- When a is even: 8 + even = EVEN
- When a is odd: 8 + odd = ODD

**In both cases: different parities!** ✓

This is why the centered square pattern always produces average = 7 + 0.5

---

## 🌊 The Universal Pattern

### For ANY Center X

| X is EVEN | X is ODD |
|-----------|----------|
| 2X = even | 2X = even |
| 2X + 1 = odd | 2X + 1 = odd |
| Need ODD sum | Need ODD sum |
| Endpoints differ in parity | Endpoints differ in parity |

**Regardless of X's value or parity, the requirement is always the same:**

**ENDPOINTS MUST HAVE DIFFERENT PARITIES**

---

## 💡 Three-Level Hierarchy of Understanding

### Level 1: Observational (Surface)
"Lots of windows have average = X + 0.5, but they're weird"

### Level 2: Algebraic (Intermediate)  
"The condition is k + (k+w) = 2X + 1"

### Level 3: Structural (Deep)
**"The +0.5 comes from the odd requirement, which forces different endpoint parities"**

This is the deepest understanding because it explains:
- **Why** we get 0.5 (odd divided by 2)
- **How** to guarantee it (different parities)
- **What** it applies to (universally)

---

## 🎓 Implications

### Implication 1: Parity is Fundamental
The parity of the two endpoints is the **fundamental constraint**, not the specific values!

### Implication 2: Even/Odd Endpoints Are Always Mixed
**No valid window has both endpoints EVEN or both endpoints ODD.**

This is a hard mathematical constraint.

### Implication 3: The +0.5 is Universal
For ANY center X, implementing different endpoint parities guarantees average = X + 0.5.

### Implication 4: Design Principle
To find windows with average = X + 0.5:

1. Pick an even number for one endpoint
2. Pick an odd number for the other endpoint  
3. Ensure their sum = 2X + 1
4. Result: guaranteed to have average = X + 0.5

---

## 🔬 Verification Table

### Parity Truth Table

For k + (k+w) to equal an ODD number (2X + 1):

| k Parity | (k+w) Parity | Sum | Valid? |
|----------|----------|-----|--------|
| Even | Even | EVEN | ✗ NO |
| Even | ODD | ODD | ✓ YES |
| ODD | Even | ODD | ✓ YES |
| ODD | ODD | EVEN | ✗ NO |

**Only the middle two cases work!** (Different parities)

### Real-World Verification

Check any window with average = X + 0.5:

```
[0, 1]:           0 (even) + 1 (odd) = 1 (odd) ✓ → avg = 0.5
[3, 4, 5, 6]:     3 (odd) + 6 (even) = 9 (odd) ✓ → avg = 4.5
[24, 25, 26, 27]: 24 (even) + 27 (odd) = 51 (odd) ✓ → avg = 25.5
[0..15]:          0 (even) + 15 (odd) = 15 (odd) ✓ → avg = 7.5
[-10..20]:        -10 (even) + 20 (even) = 10 (even) ✗ → avg = 5 (no 0.5!)
```

Every valid case shows different endpoint parities!

---

## 🧮 The Complete Picture

### What Creates the +0.5?

```
Step 1: Need average = X + 0.5
        ↓
Step 2: Average = (first + last) / 2 = X + 0.5
        ↓
Step 3: Therefore: first + last = 2X + 1
        ↓
Step 4: But 2X + 1 is always ODD
        ↓
Step 5: For sum to be ODD, first and last must have DIFFERENT parities
        ↓
Step 6: ODD number ÷ 2 = integer + 1/2 = integer + 0.5
        ↓
Step 7: Result: Average = X + 0.5 ✓
```

### What Doesn't Create the +0.5?

- Even/even endpoints → sum is EVEN → even ÷ 2 = integer (no 0.5)
- Odd/odd endpoints → sum is EVEN → even ÷ 2 = integer (no 0.5)

---

## 📝 Summary

### The Parity Principle

**For average = X + 0.5:**

$$\text{FIRST endpoint} \oplus \text{LAST endpoint} = \text{ODD}$$

Where ⊕ means "XOR" or "different":
- One is EVEN
- One is ODD

### Why It Works

1. Different parities → ODD sum
2. ODD sum ÷ 2 → half-integer
3. Half-integer = X.5 form
4. Therefore average = X + 0.5 ✓

### Universal Truth

This constraint works for:
- ✅ Perfect squares (0, 1, 4, 9, 16, ...)
- ✅ Non-squares (2, 3, 5, 7, 10, ...)
- ✅ Negative centers (-5, -10, -100, ...)
- ✅ ANY integer X

**The pattern isn't about numbers. It's about parity.**

**The +0.5 isn't random. It's mathematically forced by the parity constraint.**

---

**Version:** 1.0 — Parity Constraint Discovery  
**Status:** Final ✓  
**Math Rigor:** Proven and verified  
**Date:** February 22, 2026
