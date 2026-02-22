# Window Sum Analysis

A Python program that analyzes mathematical patterns in sequential number windows with comprehensive statistical calculations and visualizations.

---

## 📋 Overview

This program generates windows of consecutive integers and computes various statistical metrics that follow interesting mathematical patterns:

- **Window Average Formula**: Always equals `i² + 0.5` (where `i` is the iteration index)
- **Sum Divisibility**: Total sum is always exactly **3 times** the third average
- **Window Structure**: Each iteration `i` creates a window of `2×(i-1)` consecutive integers starting at `i×(i-1)+1`

---

## 🔍 How It Works

### Core Function: `windowsum(k, windowlength)`

Generates a window of consecutive integers and calculates 6 key metrics:

| Return Value | Description | Formula |
|---|---|---|
| **Window List** | Sequence of consecutive integers from `k` to `k+windowlength+1` | `range(k, k+windowlength+2)` |
| **Total Sum** | Sum of all numbers in the window | Σ(window) |
| **Average** | Mean of all numbers in the window | Sum ÷ List Length |
| **Window Average** | Average based on window length parameter | Sum ÷ Windowlength |
| **Third Average** | Sum divided by 3 | Sum ÷ 3 |
| **Last/2** | Last element divided by 2 | Last Element ÷ 2 |

### Key Mathematical Properties

#### 1️⃣ **Average = i² + 0.5**
The average of the window list always follows the formula `i² + 0.5`:
```
i=1: average = 1.5  = 1² + 0.5
i=2: average = 4.5  = 2² + 0.5
i=3: average = 9.5  = 3² + 0.5
i=9: average = 81.5 = 9² + 0.5
```

#### 2️⃣ **Sum = 3 × Third Average**
The total sum is always exactly 3 times the third average:
```
i=1: sum = 3   = 3 × 1.0
i=2: sum = 18  = 3 × 6.0
i=9: sum = 1467 = 3 × 489.0
```

---

## 📊 Output Details

### Console Table Output
The program displays a formatted table showing all iterations with their metrics:

```
Iter | Window List                  | Total Sum | Average  | Window Avg | Third Avg | Last/2
-----|------------------------------|-----------|----------|------------|-----------|--------
  1  | [1, 2]                       | 3         | 1.50     | 0.00       | 1.00      | 1.00
  2  | [3, 4, 5, 6]                 | 18        | 4.50     | 9.00       | 6.00      | 3.00
  9  | [73, 74, 75, ..., 90]        | 1467      | 81.50    | 91.69      | 489.00    | 45.00
```

### Visualization Graphs

The program generates `window_sum_analysis.png` with 4 subplots:

1. **Total Sum Growth**: Shows how the total sum grows exponentially with iterations
2. **Average Comparison**: Displays actual average vs. the expected formula (i² + 0.5)
3. **Multiple Averages**: Compares all three average types across iterations
4. **Verification Chart**: Confirms that Total Sum = 3 × Third Average

---

## 🚀 Installation & Usage

### Requirements
```bash
pip install matplotlib
```

### Run the Program
```bash
python window_sum.py
```

### Output Files Generated
- **Console Output**: Formatted table with all metrics
- **window_sum_analysis.png**: High-resolution visualization (300 DPI)

---

## 📁 Project Structure

```
window_sum/
├── window_sum.py          # Main program with enhanced formatting and graphs
└── window_sum_analysis.png # Generated visualization (after running)
```

---

## 💡 Example: Iteration 1

**Iteration**: i = 1
- **Starting Value**: 1×(1-1)+1 = 1
- **Window Length**: 2×(1-1) = 0
- **Window List**: [1, 2]
- **Total Sum**: 3
- **Average**: 3 ÷ 2 = **1.5** ✓ (equals 1² + 0.5)
- **Third Average**: 3 ÷ 3 = 1.0
- **Verification**: 3 = 3 × 1.0 ✓

---

## 💡 Example: Iteration 5

**Iteration**: i = 5
- **Starting Value**: 5×(5-1)+1 = 21
- **Window Length**: 2×(5-1) = 8
- **Window List**: [21, 22, 23, 24, 25, 26, 27, 28, 29, 30]
- **Total Sum**: 255
- **Average**: 255 ÷ 10 = **25.5** ✓ (equals 5² + 0.5)
- **Third Average**: 255 ÷ 3 = 85.0
- **Verification**: 255 = 3 × 85.0 ✓

---

## 🔧 Code Enhancements

### ✨ Improvements Made:

1. **Type Hints**: Full type annotations for better code clarity
2. **Documentation**: Comprehensive docstrings for all functions
3. **Better Formatting**: Organized console output with aligned columns
4. **Visualization**: 4-panel matplotlib graphs with multiple perspectives
5. **Data Structure**: Results collected in dictionaries for easy manipulation
6. **Formula Verification**: Visual proof of mathematical relationships
7. **High-Quality Output**: 300 DPI PNG graphs

---

## 📈 Mathematical Insights

### Why Average = i² + 0.5?

The window for iteration `i` contains `2×(i-1)+2` consecutive integers starting from `i×(i-1)+1`.

For a sequence of `n` consecutive integers starting from `a`:
- **Average** = (first + last) ÷ 2
- First element: `i×(i-1)+1`
- Last element: `i×(i-1)+1 + (2i-1)` = `i² + i`
- **Average** = (`i²-i+1 + i²+i`) ÷ 2 = `2i² + 1` ÷ 2 = **i² + 0.5** ✓

### Why Sum = 3 × Third Average?

This is a direct mathematical identity:
- **Sum** = total of all numbers
- **Third Average** = Sum ÷ 3
- Therefore: **Sum** = **3 × (Sum ÷ 3)** ✓ (Always true by definition)

---

## 🎨 Visualization Details

The generated graph includes:
- **Color-coded lines**: Different colors for each metric
- **Multiple markers**: Circles, squares, and triangles to distinguish data
- **Grid system**: Light grid for easier reading
- **Clear legends**: Labeled for each metric
- **High resolution**: 300 DPI for printing and presentations

---

## 📝 License

This project is provided as-is for educational and analytical purposes.

---

## 👨‍💻 Author

Created for mathematical pattern analysis and visualization.

**Version**: 2.0 (Enhanced with visualizations and better formatting)
