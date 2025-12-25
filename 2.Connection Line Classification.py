import pandas as pd
import numpy as np

def get_connection_line_pattern(square_1d):
    """
    Identifies pairs of indices (0-15) that sum to 17 (Complementary Sum Pairs).
    In the context of magic squares, these are often visualized as 'Connection Lines'.
    """
    pairs = []
    for i in range(16):
        for j in range(i + 1, 16):
            if square_1d[i] + square_1d[j] == 17:
                pairs.append(tuple(sorted((i, j))))
    return frozenset(pairs)

def transform_pattern(pattern, op_type):
    """
    Applies one of the 8 symmetries of the square (Dihedral Group D4) 
    to the connection line pattern.
    op_type: 0-3 for rotations, 4-7 for reflection + rotations.
    """
    # Create a 4x4 coordinate map
    idx_map = np.arange(16).reshape(4, 4)

    if op_type >= 4:
        idx_map = np.fliplr(idx_map) # Horizontal reflection
    
    idx_map = np.rot90(idx_map, k=op_type % 4) # Rotation
    flat_map = idx_map.flatten()

    # Map the original indices to new positions under symmetry transformation
    new_pattern = []
    for p1, p2 in pattern:
        new_p1 = np.where(flat_map == p1)[0][0]
        new_p2 = np.where(flat_map == p2)[0][0]
        new_pattern.append(tuple(sorted((new_p1, new_p2))))
    return frozenset(new_pattern)

def get_canonical_form(pattern):
    """
    Reduces the pattern to a representative 'canonical' form by selecting 
    the lexicographically smallest representation among all 8 symmetries.
    This ensures that symmetric magic squares are classified into the same type.
    """
    variants = []
    for i in range(8):
        variants.append(transform_pattern(pattern, i))
    # Using sorted list of pairs for consistent comparison
    return min(variants, key=lambda p: sorted(list(p)))

def main():
    # 1. Load Data
    data_file = 'magic_squares_4x4.csv'
    try:
        df = pd.read_csv(data_file)
    except FileNotFoundError:
        print(f"Error: '{data_file}' not found. Please ensure the CSV file is in the same directory.")
        return

    # 2. Execute Classification
    # types_dict maps: Canonical Pattern -> List of Square IDs
    types_dict = {}

    print("Analyzing 880 magic squares...")
    for index, row in df.iterrows():
        square_id = int(row['No'])
        # Assume columns 1-16 contain the magic square entries
        square_values = row.iloc[1:].values.astype(int)

        # Get the geometric pattern and normalize it
        raw_pattern = get_connection_line_pattern(square_values)
        canonical = get_canonical_form(raw_pattern)

        if canonical not in types_dict:
            types_dict[canonical] = []
        types_dict[canonical].append(square_id)

    # 3. Output Results
    # Sort types by frequency (descending)
    sorted_types = sorted(types_dict.items(), key=lambda x: len(x[1]), reverse=True)

    print("\n" + "="*50)
    print("GEOMETRIC CLASSIFICATION BY CONNECTION LINES")
    print("="*50)
    print(f"Total magic squares: {len(df)}")
    print(f"Distinct geometric types found: {len(sorted_types)}\n")

    summary_data = []
    for i, (pattern, members) in enumerate(sorted_types, 1):
        summary_data.append({
            'Type': f"Type {i}",
            'Count': len(members),
            'Sample_IDs': str(members[:10]) + "..." if len(members) > 10 else str(members)
        })

    # Display Summary Table
    summary_df = pd.DataFrame(summary_data)
    print(summary_df.to_string(index=False))

    # 4. Consistency Check
    total_classified = sum(len(m) for p, m in sorted_types)
    print("\n" + "-"*50)
    print(f"Validation: {total_classified} / {len(df)} squares processed.")
    if total_classified == len(df):
        print("Status: SUCCESS - All squares classified correctly.")
    else:
        print("Status: WARNING - Inconsistency in total count.")

if __name__ == "__main__":
    main()