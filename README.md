Algebraic and Geometric Classification of 4th-order Magic Squares
This repository provides the complete computational framework for the classification and analysis of all 880 4th-order magic squares, as presented in the paper: "Classification of all 880 types of 4th-order magic squares by APD".
Author: Kenichi Takemura
Overview
This project introduces a new algebraic invariant, the Alternating Power Difference (APD), to analyze the 880 Frénicle magic squares. While traditional methods focus on geometric patterns (Connection Lines), this research reveals a deeper algebraic structure, leading to the discovery of "Complete Alternating Magic Squares" (named by the author as the "Supersymmetric Clockwork (12)" or "Enkan").

Repository Structure & Execution Flow
To reproduce the findings of the paper, it is recommended to run the scripts in the following order:
1. Dataset
	•	magic_squares_4x4.csv: The fundamental dataset containing all 880 4x4 magic squares. Each row includes the Frénicle index (No.) and 16 entries in row-major order.
2. Geometric Classification
	•	classify_connection_lines.py (Script 2)
	◦	Groups squares into 12 Geometric Types (L1–L12) based on "Connection Line" patterns (pairs summing to 17).
	◦	Uses the Dihedral Group $D_4$ to ensure canonical representation.
3. Algebraic Classification (The Core)
	•	classify_by_apd.py (Script 3)
	◦	Calculates the APD profile for each square.
	◦	Groups them into 51 APD Groups (G1–G51) based on the first non-zero degree ($m_1$).
	◦	Identifies the 16 exceptional squares where $m_1 = \infty$ (G51).
4. Correlation Analysis
	•	correlation_apd_vs_geometry.py (Script 4)
	◦	Maps the relationship between Algebraic (G) and Geometric (L) classifications.
	◦	Demonstrates how APD refines and segments traditional geometric categories.
5. Deep Analysis of G51 (Complete Alternating Magic Squares)
These scripts explore the "Supersymmetric" properties of the 16 squares found in G51:
	•	detect_complete_alternating_bifurcation.py (Script 5)
	◦	Analyzes the multiset of $f$-values (diagonal sums).
	◦	Proves that G51 bifurcates into two distinct symmetric sub-types (8 squares each).
	•	verify_matrix_product_symmetries.py (Script 6)
	◦	Verifies matrix-level symmetries such as $A \cdot A = A \cdot \text{rot180}(A)$ and shared Gram matrices ($A \cdot A^T$).
	•	analyze_matrix_square_apd_persistence.py (Script 7)
	◦	Demonstrates "Algebraic Inheritance": proving that the square of a G51 matrix ($A^2$) maintains high symmetry ($m_1 \ge 4$).

Mathematical Background
Alternating Power Difference (APD)
The APD of degree $m$ for a matrix $A$ is defined as:

$$APD_m(A) = \sum_{\sigma \in S_n} \text{sgn}(\sigma) \left( \sum_{i=1}^n A_{i, \sigma(i)} \right)^m$$
A square is defined as a Complete Alternating Magic Square if:

$$\{f_A(\sigma) \mid \sigma \in A_4\} = \{f_A(\sigma) \mid \sigma \in S_4 \setminus A_4\}$$

where $f_A(\sigma)$ is the sum of elements along the permutation $\sigma$.

Requirements
	•	Python 3.8+
	•	numpy
	•	pandas
Install dependencies via pip:
Bash

pip install numpy pandas
License
This project is provided for research and educational purposes. All findings are based on exhaustive computational searches and are fully reproducible.


