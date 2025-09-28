from pyspark.sql import DataFrame
from pyspark.sql import SparkSession
from pyspark.sql.functions import col
from pyspark.sql.types import DoubleType

def pivot_summary(spark: SparkSession, desc: DataFrame):
    # Convert to pandas dataframe
    desc_p = desc.toPandas()

    #Transpose
    desc_p = desc_p.set_index("summary").transpose().reset_index()
    desc_p = desc_p.rename(columns={'index': 'field'})
    desc_p = desc_p.rename_axis('None', axis=1)


    # Convert to Spark dataframe
    descT = spark.createDataFrame(desc_p)

    # Convert metrics to double
    for c in descT.columns:
        if c == "field":
            continue

        descT = descT.withColumn(c, col(c).cast(DoubleType()))
    return descT
