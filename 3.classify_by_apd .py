import pandas as pd
import numpy as np
from itertools import permutations

def get_apd_profile(square_4x4, max_m=10):
    """
    Compute the APD profile for a 4x4 magic square.
    
    APD_m(A) = sum_{sigma in S_n} sgn(sigma) * (sum_{i=1}^n A[i, sigma(i)])^m
    
    Returns:
        (m1, apd_value): First occurrence order (m1) and its non-zero APD value.
        Returns (None, 0) if all APD_m are zero up to max_m.
    """
    indices = [0, 1, 2, 3]
    perms = list(permutations(indices))
    
    def get_sign(perm):
        """Compute the parity (sign) of a permutation."""
        n = len(perm)
        swaps = 0
        p = list(perm)
        for i in range(n):
            for j in range(i + 1, n):
                if p[i] > p[j]:
                    p[i], p[j] = p[j], p[i]
                    swaps += 1
        return 1 if swaps % 2 == 0 else -1

    f_values = []
    signs = []
    for perm in perms:
        # Diagonal sum corresponding to the permutation
        val = sum(square_4x4[i, perm[i]] for i in range(4))
        f_values.append(val)
        signs.append(get_sign(perm))
    
    f_values = np.array(f_values)
    signs = np.array(signs)

    # Search for the first non-zero APD_m
    for m in range(1, max_m + 1):
        apd_val = np.sum(signs * (f_values ** m))
        
        # Using a small epsilon to handle potential floating point issues
        if abs(apd_val) > 1e-9:
            return m, apd_val
            
    return None, 0

def main():
    # 1. Load Data
    data_file = 'magic_squares_4x4.csv'
    try:
        print(f"Loading data from {data_file}...")
        df = pd.read_csv(data_file)
    except FileNotFoundError:
        print(f"Error: '{data_file}' not found.")
        return

    # 2. Compute APD for all 880 squares
    print("Computing APD profiles for all 880 magic squares...")
    results = []
    for index, row in df.iterrows():
        no = int(row['No'])
        # Reshape the 1D array from CSV into 4x4 matrix
        square = row.iloc[1:].values.reshape(4, 4).astype(float)
        
        m1, apd_val = get_apd_profile(square)
        results.append({
            'No': no,
            'm1': m1,
            'APD_value': apd_val
        })
        
        if (index + 1) % 200 == 0:
            print(f"  Progress: {index + 1}/880 processed...")

    results_df = pd.DataFrame(results)

    # 3. Grouping by Absolute APD value (to unify chiral/symmetric pairs)
    results_df['abs_APD'] = results_df['APD_value'].abs()
    
    # Use (m1, abs_APD) as the key for classification
    # We round abs_APD to handle precision issues in grouping
    results_df['rounded_abs_APD'] = results_df['abs_APD'].round(decimals=0)
    
    grouped = results_df.groupby(['m1', 'rounded_abs_APD'], dropna=False).agg({
        'No': list,
        'APD_value': 'first' # Representative value
    }).reset_index()

    # Sort by m1 and then by the absolute APD value
    grouped = grouped.sort_values(['m1', 'rounded_abs_APD']).reset_index(drop=True)
    grouped['Group'] = [f'G{i+1}' for i in range(len(grouped))]

    # 4. Display Classification Results
    print("\n" + "="*80)
    print("APD CLASSIFICATION RESULTS")
    print("="*80)

    for _, row in grouped.iterrows():
        m1_label = int(row['m1']) if not pd.isna(row['m1']) else "inf"
        print(f"[{row['Group']}]  m1: {m1_label:<3} | |APD|: {row['rounded_abs_APD']:10,.0f} | Count: {len(row['No'])}")

    # 5. Summary Statistics
    print("\n" + "="*80)
    print("STATISTICAL SUMMARY")
    print("="*80)
    
    # Distribution of m1
    m1_dist = results_df['m1'].value_counts(dropna=False).sort_index()
    print("\nDistribution by First Occurrence Order (m1):")
    for val, count in m1_dist.items():
        label = f"m1 = {int(val)}" if not pd.isna(val) else "m1 = inf (Complete Alternating)"
        print(f"  {label:<35}: {count:>3} squares")

    print(f"\nTotal Distinct APD Groups Found: {len(grouped)}")
    print(f"Total Magic Squares Processed  : {len(results_df)}")

if __name__ == "__main__":
    main()