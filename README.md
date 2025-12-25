

# Algebraic and Geometric Classification of 4th-order Magic Squares

This repository provides the complete computational framework for the classification and analysis of all 880 4th-order magic squares, as presented in the paper: **"Classification of all 880 types of 4th-order magic squares by APD"**.

Author: **Kenichi Takemura**

## Overview

This project introduces a new algebraic invariant, the **Alternating Power Difference (APD)**, to analyze the 880 Frénicle magic squares. While traditional methods focus on geometric patterns (Connection Lines), this research reveals a deeper algebraic structure, leading to the discovery of **"Complete Alternating Magic Squares"** (named by the author as the **"Supersymmetric Clockwork (12)"** or **"Enkan"**).

---

## Repository Structure & Execution Flow

To reproduce the findings of the paper, it is recommended to run the scripts in the following order:

### 1. Dataset

* **`magic_squares_4x4.csv`**: The fundamental dataset containing all 880 4x4 magic squares. Each row includes the Frénicle index (`No.`) and 16 entries in row-major order.

### 2. Geometric Classification

* **`classify_connection_lines.py`** (Script 2)
* Groups squares into **12 Geometric Types (L1–L12)** based on "Connection Line" patterns (pairs summing to 17).
* Uses the Dihedral Group  to ensure canonical representation.



### 3. Algebraic Classification (The Core)

* **`classify_by_apd.py`** (Script 3)
* Calculates the APD profile for each square.
* Groups them into **51 APD Groups (G1–G51)** based on the first non-zero degree ().
* Identifies the 16 exceptional squares where  (G51).



### 4. Correlation Analysis

* **`correlation_apd_vs_geometry.py`** (Script 4)
* Maps the relationship between Algebraic (G) and Geometric (L) classifications.
* Demonstrates how APD refines and segments traditional geometric categories.



### 5. Deep Analysis of G51 (Complete Alternating Magic Squares)

These scripts explore the "Supersymmetric" properties of the 16 squares found in G51:

* **`detect_complete_alternating_bifurcation.py`** (Script 5)
* Analyzes the multiset of -values (diagonal sums).
* Proves that G51 bifurcates into two distinct symmetric sub-types (8 squares each).


* **`verify_matrix_product_symmetries.py`** (Script 6)
* Verifies matrix-level symmetries such as  and shared Gram matrices ().


* **`analyze_matrix_square_apd_persistence.py`** (Script 7)
* Demonstrates "Algebraic Inheritance": proving that the square of a G51 matrix () maintains high symmetry ().



---

## Mathematical Background

### Alternating Power Difference (APD)

The APD of degree  for a matrix  is defined as:


A square is defined as a **Complete Alternating Magic Square** if:



where  is the sum of elements along the permutation .

---

## Requirements

* Python 3.8+
* `numpy`
* `pandas`

Install dependencies via pip:

```bash
pip install numpy pandas

```

## License

This project is provided for research and educational purposes. All findings are based on exhaustive computational searches and are fully reproducible.

---

**Kenichi Takemura**
*2025*
