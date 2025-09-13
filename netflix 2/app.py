import pandas as pd

# Load the Netflix data
df = pd.read_csv('netflix_titles.csv.zip')

# Show the first 5 rows
print(df.head())

# Show basic info
df.info()

print(df.columns)
print(df['type'].value_counts())
print(df['country'].value_counts().head(5))
import matplotlib.pyplot as plt

# 1. Pie chart: Distribution of Movies vs TV Shows
plt.figure(figsize=(6,6))
df['type'].value_counts().plot(kind='pie', autopct='%1.1f%%', startangle=90, colors=['#66b3ff','#ff9999'])
plt.title('Distribution of Movies vs TV Shows')
plt.ylabel('')
plt.show()

# 2. Bar chart: Top 10 countries with most titles
plt.figure(figsize=(10,5))
df['country'].value_counts().head(10).plot(kind='bar', color='skyblue')
plt.title('Top 10 Countries with Most Netflix Titles')
plt.xlabel('Country')
plt.ylabel('Number of Titles')
plt.xticks(rotation=45)
plt.show()

# 3. Bar chart: Top 10 genres/listed_in
plt.figure(figsize=(12,5))
df['listed_in'].str.split(', ', expand=True).stack().value_counts().head(10).plot(kind='bar', color='orange')
plt.title('Top 10 Genres on Netflix')
plt.xlabel('Genre')
plt.ylabel('Number of Titles')
plt.xticks(rotation=45)
plt.show()

# 4. Bar chart: Top 10 directors
plt.figure(figsize=(12,5))
df['director'].dropna().value_counts().head(10).plot(kind='bar', color='green')
plt.title('Top 10 Directors on Netflix')
plt.xlabel('Director')
plt.ylabel('Number of Titles')
plt.xticks(rotation=45)
plt.show()


# 5. Bar chart: Top 10 actors/actresses
plt.figure(figsize=(12,5))
df['cast'].dropna().str.split(', ', expand=True).stack().value_counts().head(10).plot(kind='bar', color='purple')
plt.title('Top 10 Actors/Actresses on Netflix')
plt.xlabel('Actor/Actress')
plt.ylabel('Number of Titles')
plt.xticks(rotation=45)
plt.show()

# 6. Line chart: Number of titles added over the years
df['date_added'] = pd.to_datetime(df['date_added'])
df['year_added'] = df['date_added'].dt.year
titles_per_year = df['year_added'].value_counts().sort_index()

plt.figure(figsize=(10,5))
titles_per_year.plot(kind='line', marker='o', color='blue')
plt.title('Number of Titles Added Over the Years')
plt.xlabel('Year')
plt.ylabel('Number of Titles')
plt.grid()
plt.show()

# 7. Bar chart: Distribution of ratings
plt.figure(figsize=(10,5))
df['rating'].value_counts().plot(kind='bar', color='teal')
plt.title('Distribution of Ratings')
plt.xlabel('Rating')
plt.ylabel('Number of Titles')
plt.xticks(rotation=45)
plt.show()

# 8. Histogram: Distribution of release years
plt.figure(figsize=(10,5))
df['release_year'].plot(kind='hist', bins=20, color='brown', edgecolor='black')
plt.title('Distribution of Release Years')
plt.xlabel('Release Year')
plt.ylabel('Number of Titles')
plt.show()

# 9. Bar chart: Top 10 categories in "listed_in"
plt.figure(figsize=(12,5))
df['listed_in'].str.split(', ', expand=True).stack().value_counts().head(10).plot(kind='bar', color='cyan')
plt.title('Top 10 Categories in "Listed In"')
plt.xlabel('Category')
plt.ylabel('Number of Titles')
plt.xticks(rotation=45)
plt.show()

# 10. Bar chart: Content duration distribution
plt.figure(figsize=(10,5))
df['duration'].value_counts().head(10).plot(kind='bar', color='magenta')
plt.title('Content Duration Distribution')
plt.xlabel('Duration')
plt.ylabel('Number of Titles')
plt.xticks(rotation=45)
plt.show()