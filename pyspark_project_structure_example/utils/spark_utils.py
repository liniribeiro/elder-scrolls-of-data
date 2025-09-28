# e.g., start SparkSession, log helpers

from pyspark.sql import SparkSession


import os

java_home = os.environ.get("JAVA_HOME")
print(java_home)


def start_spark(app_name="PySparkStudy", master="local[*]"):
    return SparkSession.builder.appName(app_name).master(master).getOrCreate()

a = start_spark()