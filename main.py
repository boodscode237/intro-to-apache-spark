from pyspark.sql import SparkSession

def main():
    # Initialize Spark Session
    spark = SparkSession.builder \
        .appName("InsideAirbnbPractice") \
        .getOrCreate()

    print("Spark Session created successfully.")

    # Load Amsterdam Listings
    listings_path = "data/london/listings.csv"
    print(f"Loading data from {listings_path}...")
    
    df = spark.read.csv(listings_path, header=True, inferSchema=True, multiLine=True, escape='"')

    # Show first 5 rows
    print("Schema:")
    df.printSchema()
    
    print("First 5 rows:")
    df.select("id", "name", "price", "room_type").show(5)

    print(f"Total listings: {df.count()}")

    spark.stop()

if __name__ == "__main__":
    main()
