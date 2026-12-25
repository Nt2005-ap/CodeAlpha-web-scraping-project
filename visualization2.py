import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('books_dataset.csv', encoding='latin1')

df['Price'] = df['Price'].astype(str).str.extract(r'(\d+\.\d+)')[0]
df['Price'] = pd.to_numeric(df['Price'], errors='coerce')
df = df.dropna(subset=['Price'])

print("Total Books:", len(df))
print("Average Price:", round(df['Price'].mean(), 2))
print(df['Rating']. value_counts())

plt.figure(figsize=(8,5))
df['Rating'].value_counts().sort_index().plot(kind='bar', color='skyblue')
plt.title('Books by Rating')
plt.xlabel('Rating')
plt.ylabel('Number of Books')
plt.tight_layout()
plt.savefig('graph1_rating_bar.png')
plt.show()

plt.figure(figsize=(8,5))
plt.hist(df['Price'], bins=20, color='lightgreen', edgecolor='black')
plt.title('Price Distribution of Books')
plt.xlabel('Price')
plt.ylabel('Number of Books')
plt.tight_layout()
plt.savefig('graph2_price_histogram.png')
plt.show()

plt.figure(figsize=(7,7))
df['Availability'].value_counts().plot(kind='pie', autopct='%1.1f%%', startangle=90)
plt.title('Availability of Books')
plt.ylabel('')
plt.tight_layout()
plt.savefig('graph3_availability_pie.png')
plt.show()

plt.figure(figsize=(8,5))
df.boxplot(column='Price', by='Rating')
plt.title('Price by Rating')
plt.suptitle('')
plt.xlabel('Rating')
plt.ylabel('Price')
plt.tight_layout()
plt.savefig('graph4_rating_price_box.png')
plt.show()

print("Done! 4 Graphs Created Successfully.")