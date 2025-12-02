import dask.dataframe as dd

def main():
    # Contoh: baca data CSV — ganti path ke file CSV kamu
    # Misalnya kamu punya file lokal: "data/mydata.csv"
    df = dd.read_csv("data/*.csv")  # cocokkan dengan folder/data kamu

    print("Dask DataFrame info:")
    print(df.dtypes)
    print(df.head())

    # Contoh groupby: misalnya kolom "category" dan kolom numeric "value"
    grouped = df.groupby("category").value.mean()

    print("\nGroupBy — rata-rata per kategori (lazy):")
    print(grouped)

    result = grouped.compute()
    print("\nHasil compute():")
    print(result)

if __name__ == "__main__":
    main()
