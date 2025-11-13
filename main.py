import polars as pl

# Example usage of polars
df = pl.DataFrame({
    "name": ["Alice", "Bob", "Charlie"],
    "age": [25, 30, 35],
    "city": ["New York", "London", "Paris"]
})

print("Polars DataFrame:")
print(df)
