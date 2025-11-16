from pyspark.sql import SparkSession
from pyspark import SparkContext
sc=SparkContext()
ss=SparkSession(sc)

df=ss.read.csv("hdfs://namenode:9000/data/iris.csv")

df.show()


