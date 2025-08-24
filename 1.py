import pandas as pd

df = pd.read_csv('multilingual_mobile_app_reviews_2025.csv')

print(df.head())

print(df.info())

print(df.describe())