import pandas as pd
df = pd.read_csv("data/raw/rides.csv")
print(df.head(10))

# data info
df.info()
df.describe()

#cleaning raw data
df = df.dropna()        # removes missing values
df = df.drop_duplicates()   #removes duplicates
df['ride_date'] = pd.to_datetime(df['pickup_time'])   # convert date and time

# feature engineering
df['hour'] = df['ride_date'].dt.hour
df['day'] = df['ride_date'].dt.day_name()
df['month'] = df['ride_date'].dt.month

df.to_csv('data/processed/cleaned_rides.csv',index=False)
