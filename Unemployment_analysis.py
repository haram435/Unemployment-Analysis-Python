import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset (from kaggle)
df = pd.read_csv("C:\\Users\\PMYLS\\OneDrive\\Desktop\\ML Algorithms\\Unemployment Analysis\\Unemployment in india.csv")

# Data Preprocessing
df.dropna(inplace=True)
df.columns = df.columns.str.strip()
df = df.apply(lambda col:  col.str.strip() if col.dtype == 'object' else col)
df['Date'] = pd.to_datetime(df['Date'], format='%d-%m-%Y')
df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month

# Unemployment Trend Over Time
plt.figure(figsize=(12,6))
sns.lineplot(x='Date',y='Estimated Unemployment Rate (%)',data=df)
plt.title("Unemployment Rate Over Time")
plt.show()

# Covid-19 Impact
pre_covid = df[df['Year'] < 2020]
covid = df[(df['Year'] >= 2020) & (df['Year'] <= 2021)]

plt.figure(figsize=(12,6))
sns.lineplot(x='Date',y='Estimated Unemployment Rate (%)',data=pre_covid,label="Before Covid")
sns.lineplot(x='Date',y='Estimated Unemployment Rate (%)',data=covid,label="During Covid")
plt.title("Impact of Covid-19 on Unemployment")
plt.legend()
plt.show()

# Seasonal Trend
monthly_avg = df.groupby('Month')['Estimated Unemployment Rate (%)'].mean()
monthly_avg.plot(kind='bar',figsize=(10,5))
plt.title('Average Monthly Unemployment Rate')
plt.show()

# Reigon Wise Impacts
region_avg = df.groupby('Region')['Estimated Unemployment Rate (%)'].mean().sort_values(ascending=False)
region_avg.plot(kind='bar',figsize=(12,6))
plt.title('Region Wise Average Unemployment Rate')
plt.show()




