from pathlib import Path

import polars as pl
import datetime  as dt


df = pl.DataFrame(
    {
        'name': ["Alice Archer", "Ben Brown", "Chloe Cooper", "Daniel Donovan"],
        'birthdate': [
            dt.date(1997, 1, 10),
            dt.date(1985, 2, 15),
            dt.date(1983, 3, 22),
            dt.date(1981, 4, 30),
        ],
        "weight": [57.9, 72.5, 53.6, 83.1],  # (kg)
        "height": [1.56, 1.77, 1.65, 1.75],  # (m)
    }
)

print(df)

# Example writing and reading with polars
path = Path("data/output.csv")
path.parent.mkdir(parents=True, exist_ok=True)
df.write_csv(path)


# Reading csv
df_csv = pl.read_csv(path, try_parse_dates=True)
print(df_csv)


#%%
# Expressions and contexts
# Module and flexible way to express data transformations
# Context select

result = df.select(pl.col('name'),
                   pl.col('birthdate').alias('birth_date'),
                   (pl.col('weight') / (pl.col('height') ** 2)).alias('bmi')
                   )

result
#%%
# Expression expansion example
result = df.select(
    pl.col("name"),
    (pl.col("weight", "height") * 0.95).round(2).name.suffix("-5%"),
)
print(result)
#%%
# with_columns -> add column into dataframe

result = df.with_columns(
    birth_year_li=pl.col('birthdate').dt.year(),
    bmi=pl.col('weight') / pl.col('height') ** 2
)

print(result)
#%%
# Filter -> create a second dataset with a subset of the rows
result = df.filter(pl.col('birthdate').dt.year() < 1990)
print(result)

#%%
result = df.filter(
     pl.col('birthdate').is_between(dt.date(1982, 12, 31), dt.date(1996, 1, 1)),
     pl.col('height') > 1.7
 )
print(result)
#%%
# Group by -> group together the rows that share the same  value across one or more expressions
result =  df.group_by(
    (pl.col('birthdate').dt.year() // 10*10).alias('decade'), maintain_order=True).len()

print(result)
#%%
# Using aggregation with group_by
result =  df.group_by(
    (pl.col('birthdate').dt.year() // 10*10).alias('decade'), maintain_order=True).agg(
    pl.len().alias('sample_size'),
    pl.col('weight').mean().round(2).alias('avg_weight'),
    pl.col('height').max().alias('tallest')
)

print(result)
#%%
result = (
    df.with_columns(
        (pl.col("birthdate").dt.year() // 10 * 10).alias("decade"),
        pl.col("name").str.split(by=" ").list.first(),
    )
    .select(
        pl.all().exclude("birthdate"),
    )
    .group_by(
        pl.col("decade"),
        maintain_order=True,
    )
    .agg(
        pl.col("name"),
        pl.col("weight", "height").mean().round(2).name.prefix("avg_"),
    )
)
print(result)

#%%
# Combining dataframes
df2 = pl.DataFrame(
    {
        "name": ["Ben Brown", "Daniel Donovan", "Alice Archer", "Chloe Cooper"],
        "parent": [True, False, False, False],
        "siblings": [1, 2, 3, 4],
    }
)

print(df.join(df2, on="name", how="left"))

#%%
# Concat dataframes
df3 = pl.DataFrame(
    {
        "name": ["Ethan Edwards", "Fiona Foster", "Grace Gibson", "Henry Harris"],
        "birthdate": [
            dt.date(1977, 5, 10),
            dt.date(1975, 6, 23),
            dt.date(1973, 7, 22),
            dt.date(1971, 8, 3),
        ],
        "weight": [67.9, 72.5, 57.6, 93.1],  # (kg)
        "height": [1.76, 1.6, 1.66, 1.8],  # (m)
    }
)

print(pl.concat([df, df3], how="vertical"))
#%%
# show types and first rows
print(df.glimpse(return_as_string=True))

#%%
# show last rows
print(df.tail(3))

#%%
# show arbitrary number

import random

random.seed(42)  # For reproducibility.

print(df.sample(2))
#%%
#Describe
print(df.describe())

#%%
#schema
df.schema
#%%