
import polars as pl

file_path = "polars_user_guide/data/iris.csv"
iris = pl.read_csv(file_path)
#%%
# Eager api, read the dataset, filter, calculate the mean, all separated
# Every step is executed immediately,
df_small = iris.filter(pl.col('sepal_length') > 5)
df_agg = df_small.group_by('species').agg(pl.col('sepal_width').mean())
df_agg

#%%
# using lazy api we: apply filters when loading the dataset
q = (
    pl.scan_csv(file_path)
    .filter(pl.col("sepal_length") > 5)
    .group_by("species")
    .agg(pl.col("sepal_width").mean())
)

#%%
# pandas explain the query before collect
# it shows the plan and optimizations that polars will apply

q.explain()

#%%
df = q.collect()
df
#%%
#To query in streaming

q1 = (
    pl.scan_csv(file_path)
    .filter(pl.col("sepal_length") > 5)
    .group_by("species")
    .agg(pl.col("sepal_width").mean())
)
df = q1.collect(engine="streaming")


#%%
# Inspecting a streaming query

q1 = (
    pl.scan_csv(file_path)
    .filter(pl.col("sepal_length") > 5)
    .group_by("species")
    .agg(
        mean_width=pl.col("sepal_width").mean(),
        mean_width2=pl.col("sepal_width").sum() / pl.col("sepal_length").count(),
    )
    .show_graph(plan_stage="physical", engine="streaming")
)
#%%
