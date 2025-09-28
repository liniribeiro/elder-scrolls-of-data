# Elder Scrolls Of Data

Adventures in PySpark, Pandas and Polars, written in the ancient scrolls of big data.

----
Spark requires Java 17 to be installed and configured in your environment.
Linux: 
```
sudo apt update
sudo apt install openjdk-17-jdk -y
java -version
```

MacOS: 
```
brew install openjdk@17

# For zsh (default on modern macOS)
echo 'export JAVA_HOME="$(brew --prefix)/opt/openjdk@17"' >> ~/.zshrc
echo 'export PATH="$JAVA_HOME/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc

java -version
```


### Technologies 

- [Apache Spark](https://spark.apache.org/)
- [Pyspark](https://pypi.org/project/pyspark/)
- [Pyspark Cookbook Git repo](https://github.com/PacktPublishing/PySpark-Cookbook)
- [Pandas](https://pypi.org/project/pandas/)
- [Polars](https://pypi.org/project/polars/)

## About Spark 


Spark is a powerful, flexible, open source, data processing and querying engine.



## Questions

<details>
  <summary>To use spark in prod, we need to provide an infra cluster for spark? </summary>

  >  Yes, Spark is designed to run on a cluster of machines to handle large-scale data processing. In a production environment, you typically set up a Spark cluster using a cluster manager like Apache Hadoop YARN, Apache Mesos, or Kubernetes. This allows Spark to distribute tasks across multiple nodes, providing scalability and fault tolerance.
</details>


<details>
  <summary>Can we use spark in local machine? </summary>

  >  Yes, you can run Spark in local mode on your machine for development and testing purposes. In local mode, Spark runs as a single JVM process, which is suitable for small datasets and debugging. You can configure Spark to run in local mode by setting the master URL to "local" or "local[*]" (where * indicates the number of available CPU cores). However, for production workloads and large datasets, it's recommended to use a proper Spark cluster setup.
</details>

<details>
  <summary>There's a way to run spark scripts directly in SageMaker without configurate a Cluster?</summary>

  > Yes, you can run Spark scripts directly in Amazon SageMaker without setting up a separate Spark cluster by using the SageMaker Spark container. This container allows you to run PySpark jobs on SageMaker's managed infrastructure. You can create a SageMaker notebook instance or a SageMaker training job that uses the Spark container to execute your PySpark code. This approach leverages SageMaker's capabilities while simplifying the process of running Spark jobs without needing to manage a separate cluster.
</details>


<details>
  <summary>How can I mesure if a feature is good?</summary>

  > A good feature is one that has a strong correlation with the target variable, provides unique information not captured by other features, and improves the performance of your machine learning model. You can assess feature quality using techniques such as correlation analysis, feature importance scores from models, and evaluating model performance with and without the feature.
</details>



<details>
  <summary>XXX</summary>

  > XXX
</details>




## Common errors 

<details>
  <summary>ConnectionRefusedError: [Errno 61] Connection refused</summary>

  > Seems like there's not enough space to cache the dataFrame in memory! This is an RDD long linkage error due to memory overflow in JVM
</details>

## NOTES

> - Parquet files are compressed, when loaded to memory they will be decompressed which will lead to significant size increase.
> 


## Links  

- [Spark Data Types](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/data_types.html)