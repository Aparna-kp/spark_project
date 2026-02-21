from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("AirlineTest").getOrCreate()

data = [
    ("AI101", "Chennai", "Delhi", 5000),
    ("AI202", "Mumbai", "London", 45000),
    ("AI303", "Bangalore", "Dubai", 20000)
]

columns = ["FlightNumber", "Source", "Destination", "TicketPrice"]

df = spark.createDataFrame(data, columns)

df.show()

spark.stop()