import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the File
df = pd.read_csv('books_dataset.csv')
print("Total Books:", len(df))

# 2. Clean Price - Remove £ symbol and convert to number
df['Price'] = df['Price'].str.replace(r'[^0-9.]', '', regex=True).astype(float)

# 3. Basic Information
print("\n--- BASIC STATS ---")
print(df.describe())
print("\n--- RATING COUNT ---")
print(df['Rating'].value_counts())
print("\n--- AVAILABILITY ---")
print(df['Availability'].value_counts())

# 4. Top 5 Most Expensive Books
print("\n--- TOP 5 MOST EXPENSIVE BOOKS ---")
print(df.sort_values(by='Price', ascending=False).head(5))

# 5. Top 5 Cheapest Books
print("\n--- TOP 5 CHEAPEST BOOKS ---")
print(df.sort_values(by='Price').head(5))

# 6. Graph 1 - Rating Count
df['Rating'].value_counts().plot(kind='bar', color='skyblue')
plt.title('Number of Books by Rating')
plt.xlabel('Rating')
plt.ylabel('Count')
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the File
df = pd.read_csv('books_dataset.csv')
print("Total Books:", len(df))

# 2. Clean Price - Remove £ symbol and convert to number
df['Price'] = df['Price'].str.replace(r'[^0-9.]', '', regex=True).astype(float)

# 3. Basic Information
print("\n--- BASIC STATS ---")
print(df.describe())
print("\n--- RATING COUNT ---")
print(df['Rating'].value_counts())
print("\n--- AVAILABILITY ---")
print(df['Availability'].value_counts())

# 4. Top 5 Most Expensive Books
print("\n--- TOP 5 MOST EXPENSIVE BOOKS ---")
print(df.sort_values(by='Price', ascending=False).head(5))

# 5. Top 5 Cheapest Books
print("\n--- TOP 5 CHEAPEST BOOKS ---")
print(df.sort_values(by='Price').head(5))

# 6. Graph 1 - Rating Count
df['Rating'].value_counts().plot(kind='bar', color='skyblue')
plt.title('Number of Books by Rating')
plt.xlabel('Rating')
plt.ylabel('Count')
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the File
df = pd.read_csv('books_dataset.csv')
print("Total Books:", len(df))

# 2. Clean Price - Remove £ symbol and convert to number
df['Price'] = df['Price'].str.replace(r'[^0-9.]', '', regex=True).astype(float)

# 3. Basic Information
print("\n--- BASIC STATS ---")
print(df.describe())
print("\n--- RATING COUNT ---")
print(df['Rating'].value_counts())
print("\n--- AVAILABILITY ---")
print(df['Availability'].value_counts())

# 4. Top 5 Most Expensive Books
print("\n--- TOP 5 MOST EXPENSIVE BOOKS ---")
print(df.sort_values(by='Price', ascending=False).head(5))

# 5. Top 5 Cheapest Books
print("\n--- TOP 5 CHEAPEST BOOKS ---")
print(df.sort_values(by='Price').head(5))

# 6. Graph 1 - Rating Count
df['Rating'].value_counts().plot(kind='bar', color='skyblue')
plt.title('Number of Books by Rating')
plt.xlabel('Rating')
plt.ylabel('Count')
plt.savefig('graph_rating.png')
plt.close()

# 7. Graph 2 - Price Distribution
df['Price'].plot(kind='hist', bins=10, color='orange')
plt.title('Price Distribution of Books')
plt.xlabel('Price (£)')
plt.savefig('graph_price.png')
plt.close()

print("\nEDA COMPLETED!")