#### Book Notes

> When using the DataframeApi your PySpark code should provide comparable performance with Scala. 
> If you're using UDF or working with RDDs, you may see a performance hit compared to Scala.


> In order to perform the schema inference, Spark must do two passes over the dataset: 
> - first  is to figure it out the type of each column 
> - second pass to do the actual parsing
> I f you know the schema that you want to use for a file ahead of time, you can create an instance of `StructType` and pass it to the Reader API via schema function.
> This can have a significant performance improvement when reading large files.


> Pandas dataframes reside in memory, so they are limited by the amount of RAM on your machine.
> Spark DataFrames are distributed, so they can be much larger than the memory of a single machine. 

> A good feature has two properties:
> 



## Glossary
- **RDD**: Resilient Distributed Dataset, the fundamental data structure of Spark, representing an immutable distributed collection of objects that can be processed in parallel.
- **DataFrame**: A distributed collection of data organized into named columns, similar to a table in a relational database, built on top of RDDs.
- **UDF**: User-Defined Function, a custom function created by users to perform operations on DataFrame columns.
- **Transpose**: The process of swapping rows and columns in a DataFrame or matrix. This is used for various data manipulation and analysis tasks such as reshaping data, performing matrix operations, and preparing data for machine learning algorithms.


## Linkage exercise data
Pair of patients records that matches according with several criteria.
Each matching field is assigned a numerical score 0, 1, based upon how similar the values are.
The data was hand labeled to identify which pairs represent the same person.

We will use those attributes to find the records thar refers to the same person. 

So here we have the dataset manually labeled is_match (1 if the records are the same person, 0 otherwise).
We will use the other attributes to predict the value of is_match. 

To identify the best features, we have to analyze the data that match, and the data that don't match, and see which features are more correlated with the target variable.
How do we check if the features are coreleted with the target variable?
We can use the correlation matrix to see how the features are correlated with each other and with the target variable.

> Get the summary of data with the target and without the target 
> check the mean difference between them 
> the diference should be high for the features that are correlated with the target variable.

### Analysis Steps
- [] Get an overall feel about the data, looking into its summary statistics, schema, and a few sample records.
- [] Understand how the values are correlated with each other.
- [] Identify the most important features that are correlated with the target variable.
- [] Clean the data, handling missing values, duplicates, and outliers.
- [] Transform the data, scaling numerical features, encoding categorical variables, and creating new features.
- [] Split the data into training and testing sets.
- [] Train a machine learning model using the training set.
- [] Evaluate the model's performance using the testing set.
- [] Tune the model's hyperparameters to improve its performance.
- [] Validate the model using cross-validation techniques.
- [] Interpret the model's results and extract insights.
- [] Communicate the findings and results to stakeholders through visualizations and reports.
- [] Deploy the model into a production environment for real-time predictions.
- [] Monitor the model's performance over time and retrain it as necessary with new data.
- [] Document the entire analysis process, including data sources, methodologies, and results for future reference.
- [] Ensure compliance with data privacy and security regulations throughout the analysis process.
- [] Collaborate with team members and stakeholders to gather feedback and improve the analysis.

