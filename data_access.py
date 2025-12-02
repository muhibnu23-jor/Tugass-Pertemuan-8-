import dask.dataframe as dd

# ===========================
# 1. LOAD DATA CSV DENGAN DASK
# ===========================

# Contoh file CSV bawaan Dask
# Kamu bisa ganti path di bawah dengan path file kamu sendiri
df = dd.read_csv(
    "https://raw.githubusercontent.com/dask/dask/main/dask/data/iris.csv"
)

print("\n=== 5 DATA TERATAS ===")
print(df.head())

# ===========================
# 2. MENGETAHUI TIPE DATA
# ===========================
print("\n=== INFO DTYPE ===")
print(df.dtypes)

# ===========================
# 3. DESCRIPTIVE STATISTICS
# ===========================
print("\n=== DESKRIPSI DATA ===")
print(df.describe().compute())

# ===========================
# 4. FILTER DATA
# ===========================
filtered = df[df["sepal_length"] > 5.0]
print("\n=== FILTER sepal_length > 5.0 (HEAD) ===")
print(filtered.head())

# ===========================
# 5. GROUPBY
# ===========================
print("\n=== MEAN PER SPESIES ===")
print(df.groupby("species").mean().compute())

# ===========================
# 6. MENGHITUNG JUMLAH ROW
# ===========================
print("\n=== JUMLAH ROW ===")
print(df.shape[0].compute())
