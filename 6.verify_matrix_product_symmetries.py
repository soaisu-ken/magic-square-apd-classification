import pandas as pd
import numpy as np
from collections import defaultdict

# データ読み込み
df = pd.read_csv('magic_squares_4x4.csv')

# 完全交代魔方陣の番号
perfect_alternating = [2, 87, 100, 179, 211, 285, 318, 376, 448, 482, 617, 619, 645, 665, 777, 793]

# 各魔方陣を取得
squares = {}
for ms_no in perfect_alternating:
    square = df[df['No'] == ms_no].iloc[0, 1:].values.reshape(4, 4).astype(int)
    squares[ms_no] = square

print("="*100)
print("完全交代魔方陣の行列積対称性検証")
print("="*100)
print()

# 180度回転を定義
def rotate_180(matrix):
    return np.rot90(matrix, k=2)

# 行列積の辞書（結果 -> 計算式リスト）
product_dict = defaultdict(list)

print("【ステップ1】各魔方陣について A×A, A×rot180(A), A×A^T を計算")
print("-"*100)
print()

# 各魔方陣について3種類の積を計算
for ms_no in perfect_alternating:
    A = squares[ms_no]
    A_180 = rotate_180(A)
    A_T = A.T
    
    # 1. A × A (自己積、0度)
    prod_0 = np.dot(A, A)
    key_0 = tuple(prod_0.flatten())
    product_dict[key_0].append(f"No.{ms_no} x 0deg")
    
    # 2. A × rot180(A) (180度回転との積)
    prod_180 = np.dot(A, A_180)
    key_180 = tuple(prod_180.flatten())
    product_dict[key_180].append(f"No.{ms_no} x 180deg")
    
    # 3. A × A^T (転置との積)
    prod_T = np.dot(A, A_T)
    key_T = tuple(prod_T.flatten())
    product_dict[key_T].append(f"No.{ms_no} x Transpose")
    
    print(f"No.{ms_no}:")
    print(f"  A × A のトレース: {np.trace(prod_0)}")
    print(f"  A × rot180(A) のトレース: {np.trace(prod_180)}")
    print(f"  A × A^T のトレース: {np.trace(prod_T)}")
    print()

print()
print("="*100)
print("【ステップ2】一致するパターンの抽出")
print("="*100)
print()

# 一致するパターンを抽出（2つ以上の式が同じ結果を生む場合）
matching_patterns = {k: v for k, v in product_dict.items() if len(v) >= 2}

print(f"一致するパターンの総数: {len(matching_patterns)}")
print()

# パターンを表示
for idx, (result_key, formulas) in enumerate(sorted(matching_patterns.items()), 1):
    result_matrix = np.array(result_key).reshape(4, 4)
    print(f"【一致パターン {idx}】")
    print(f"結果の行列:")
    print(result_matrix)
    print(f"該当する計算式 ({len(formulas)}個):")
    for formula in sorted(formulas):
        print(f"  - {formula}")
    print()
    print("-"*100)
    print()

print()
print("="*100)
print("【ステップ3】パターンの分類")
print("="*100)
print()

# パターンを種類別に分類
patterns_by_type = {
    '0deg vs 180deg': [],
    'Transpose同士': [],
    '混合': []
}

for result_key, formulas in matching_patterns.items():
    result_matrix = np.array(result_key).reshape(4, 4)
    
    # 0degと180degの一致をチェック
    has_0deg = any('0deg' in f for f in formulas)
    has_180deg = any('180deg' in f for f in formulas)
    has_transpose = any('Transpose' in f for f in formulas)
    
    if has_0deg and has_180deg and not has_transpose:
        patterns_by_type['0deg vs 180deg'].append((result_matrix, formulas))
    elif has_transpose and not (has_0deg or has_180deg):
        patterns_by_type['Transpose同士'].append((result_matrix, formulas))
    else:
        patterns_by_type['混合'].append((result_matrix, formulas))

print("【パターン分類の結果】")
print()

for pattern_type, patterns in patterns_by_type.items():
    print(f"■ {pattern_type}: {len(patterns)}個")
    if len(patterns) > 0:
        print()
        for idx, (matrix, formulas) in enumerate(patterns, 1):
            print(f"  パターン {idx}:")
            for formula in sorted(formulas):
                print(f"    {formula}")
        print()

print()
print("="*100)
print("【ステップ4】対応関係の検証")
print("="*100)
print()

# 各魔方陣について A×A と A×rot180(A) が一致するかチェック
print("【検証1】A × A = A × rot180(A) となる魔方陣")
print("-"*100)
print()

for ms_no in perfect_alternating:
    A = squares[ms_no]
    A_180 = rotate_180(A)
    
    prod_self = np.dot(A, A)
    prod_180 = np.dot(A, A_180)
    
    is_equal = np.array_equal(prod_self, prod_180)
    
    print(f"No.{ms_no}: {'✓ 一致' if is_equal else '✗ 不一致'}")
    
    if not is_equal:
        print(f"  差分の最大値: {np.max(np.abs(prod_self - prod_180))}")

print()
print()

# 転置積のペアをチェック
print("【検証2】A₁ × A₁^T = A₂ × A₂^T となるペア")
print("-"*100)
print()

transpose_pairs = []
for i, ms_no1 in enumerate(perfect_alternating):
    A1 = squares[ms_no1]
    prod1 = np.dot(A1, A1.T)
    
    for ms_no2 in perfect_alternating[i+1:]:
        A2 = squares[ms_no2]
        prod2 = np.dot(A2, A2.T)
        
        if np.array_equal(prod1, prod2):
            transpose_pairs.append((ms_no1, ms_no2))
            print(f"✓ No.{ms_no1} と No.{ms_no2} の転置積が一致")

if len(transpose_pairs) == 0:
    print("転置積が一致するペアは見つかりませんでした")

print()
print()

print("="*100)
print("【統計サマリー】")
print("="*100)
print()
print(f"完全交代魔方陣の総数: {len(perfect_alternating)}")
print(f"計算した積の総数: {len(perfect_alternating) * 3} (各魔方陣につき3種類)")
print(f"一意な結果の数: {len(product_dict)}")
print(f"一致パターンの数: {len(matching_patterns)}")
print()
print(f"A × A = A × rot180(A) となる魔方陣: {len(patterns_by_type['0deg vs 180deg'])}個")
print(f"転置積が一致するペア: {len(patterns_by_type['Transpose同士'])}個")
print()

# 詳細な対応表
print("="*100)
print("【詳細対応表】")
print("="*100)
print()

print("■ A × A = A × rot180(A) のグループ")
print()
for matrix, formulas in patterns_by_type['0deg vs 180deg']:
    nos = [int(f.split()[0].replace('No.', '')) for f in formulas if '0deg' in f]
    print(f"  No.{nos[0]}")

print()
print("■ 転置積が一致するペアのグループ")
print()
for matrix, formulas in patterns_by_type['Transpose同士']:
    nos = [int(f.split()[0].replace('No.', '')) for f in formulas]
    print(f"  ({nos[0]}, {nos[1]})")

print()
print()
print("="*100)
print("検証完了")
print("="*100)