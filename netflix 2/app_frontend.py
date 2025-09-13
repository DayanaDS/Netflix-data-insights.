import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# --------------------- Custom CSS ---------------------
page_bg_img = '''
<style>
.stApp {
    background-image: url("background.jpg");
    background-size: cover;
    background-repeat: no-repeat;
    background-attachment: fixed;
}
body {
    font-family: 'Arial', sans-serif;
    color: #333333;
}
h1, h2, h3 {
    color: #E50914; /* Netflix red */
}
</style>
'''
st.markdown(page_bg_img, unsafe_allow_html=True)

# --------------------- Logo ---------------------
st.image("logo.jpg", width=200)

# --------------------- Sidebar ---------------------
st.sidebar.title("Navigation")
section = st.sidebar.radio("Go to", ["Overview", "Visualizations", "Insights", "Search Movie", 
                                     "Missing Directors", "Watchlist", "Rate & Review", 
                                     "Actors", "Advanced Features"])

# --------------------- Load Data ---------------------
df = pd.read_csv('netflix_titles.csv.zip')

# Convert duration to numeric for filtering
df['duration_int'] = df['duration'].str.extract('(\d+)').astype(float)

# --------------------- Sidebar Filters ---------------------
countries = st.sidebar.multiselect("Select Countries", df['country'].dropna().unique())
if countries:
    df = df[df['country'].isin(countries)]

years = st.sidebar.slider("Select Release Year Range", int(df['release_year'].min()), int(df['release_year'].max()), (2000, 2020))
df = df[(df['release_year'] >= years[0]) & (df['release_year'] <= years[1])]

genres = st.sidebar.multiselect("Select Genres", df['listed_in'].str.split(', ', expand=True).stack().unique())
if genres:
    df = df[df['listed_in'].str.contains('|'.join(genres), na=False)]

# --------------------- Overview ---------------------
if section == "Overview":
    st.title("Netflix Data Analysis Dashboard")
    st.metric("Total Titles", len(df))
    st.metric("Movies", len(df[df['type'] == 'Movie']))
    st.metric("TV Shows", len(df[df['type'] == 'TV Show']))

    st.subheader("Top Genres and Countries")
    top_genres = df['listed_in'].str.split(', ', expand=True).stack().value_counts().head(5)
    st.write("Top Genres:")
    st.write(top_genres)
    top_countries = df['country'].value_counts().head(5)
    st.write("Top Countries:")
    st.write(top_countries)

    st.subheader("Number of Titles by Type")
    fig, ax = plt.subplots()
    df['type'].value_counts().plot(kind='bar', color=['#66b3ff', '#ff9999'], ax=ax)
    ax.set_xlabel('Type')
    ax.set_ylabel('Number of Titles')
    ax.set_title('Movies vs TV Shows')
    st.pyplot(fig)

    st.dataframe(df)

# --------------------- Visualizations ---------------------
elif section == "Visualizations":
    st.title("Visualizations")

    st.subheader("Distribution of Movies vs TV Shows")
    fig1, ax1 = plt.subplots()
    df['type'].value_counts().plot(kind='pie', autopct='%1.1f%%', startangle=90, colors=['#66b3ff', '#ff9999'], ax=ax1)
    ax1.set_ylabel('')
    st.pyplot(fig1)

    st.subheader("Top 10 Countries with Most Titles")
    fig2, ax2 = plt.subplots()
    df['country'].value_counts().head(10).plot(kind='bar', color='skyblue', ax=ax2)
    plt.xticks(rotation=45)
    st.pyplot(fig2)

    st.subheader("Top 10 Genres")
    fig3, ax3 = plt.subplots()
    df['listed_in'].str.split(', ', expand=True).stack().value_counts().head(10).plot(kind='bar', color='orange', ax=ax3)
    plt.xticks(rotation=45)
    st.pyplot(fig3)

    st.subheader("Word Cloud: Descriptions")
    text = " ".join(df['description'].dropna())
    wordcloud = WordCloud(width=800, height=400, background_color='black', colormap='Reds').generate(text)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.imshow(wordcloud, interpolation='bilinear')
    ax.axis('off')
    st.pyplot(fig)

# --------------------- Insights ---------------------
elif section == "Insights":
    st.title("Key Insights")
    st.write(f"Total Titles in Filtered Dataset: {len(df)}")
    st.write(f"Most Common Genre: {df['listed_in'].str.split(', ', expand=True).stack().value_counts().idxmax()}")
    st.write(f"Country with Most Titles: {df['country'].value_counts().idxmax()}")
    st.write(f"Most Common Rating: {df['rating'].value_counts().idxmax()}")
    st.write(f"Year with Most Titles: {df['release_year'].value_counts().idxmax()}")

    st.subheader("Content Trends Over Time")
    st.line_chart(df['release_year'].value_counts().sort_index())

# --------------------- Search Movie ---------------------
elif section == "Search Movie":
    st.title("Search Movie/TV Show")

    # Netflix login
    st.markdown("""
    <a href="https://www.netflix.com/login" target="_blank">
        <button style="background-color:#E50914;color:white;padding:15px;font-size:18px;border:none;border-radius:8px;cursor:pointer;">
            Login to Netflix
        </button>
    </a>
    <p style="font-size:14px;color:gray;">(Login first)</p>
    """, unsafe_allow_html=True)

    search_name = st.text_input("Enter Movie/TV Show Name:")
    if search_name:
        search_name = search_name.strip().lower()
        df['title_cleaned'] = df['title'].str.strip().str.lower()
        search_data = df[df['title_cleaned'].str.contains(search_name, na=False)]
        if not search_data.empty:
            st.write(f"Found {len(search_data)} result(s):")
            for _, row in search_data.iterrows():
                st.write(f"*Title:* {row['title']}")
                st.write(f"*Type:* {row['type']}")
                st.write(f"*Rating:* {row['rating']}")
                st.write(f"*Country:* {row['country']}")
                st.write(f"*Director:* {'Missing' if pd.isna(row['director']) else row['director']}")
                st.write(f"*Description:* {row['description']}")
                netflix_url = f"https://www.netflix.com/search?q={row['title'].replace(' ', '%20')}"
                st.markdown(f"""
                <a href="{netflix_url}" target="_blank">
                    <button style="background-color:#E50914;color:white;padding:10px;border:none;border-radius:5px;cursor:pointer;">
                        Open on Netflix
                    </button>
                </a>
                """, unsafe_allow_html=True)
                st.write("---")
        else:
            st.write("No results found.")

# --------------------- Missing Directors ---------------------
elif section == "Missing Directors":
    st.title("Missing Directors")
    missing_directors = df[df['director'].isna()]
    st.write(f"Total Titles with Missing Directors: {len(missing_directors)}")
    st.dataframe(missing_directors[['title', 'type', 'country', 'rating', 'description']])

# --------------------- Watchlist ---------------------
elif section == "Watchlist":
    st.title("Watchlist")
    if "watchlist" not in st.session_state:
        st.session_state.watchlist = []

    new_item = st.text_input("Add Movie/Show:")
    category = st.selectbox("Select Category", ["Movie", "TV Show", "Other"])
    if st.button("Add"):
        if new_item:
            st.session_state.watchlist.append({"title": new_item, "category": category})
            st.success(f"'{new_item}' added!")
        else:
            st.warning("Enter valid name.")

    if st.session_state.watchlist:
        remove_item = st.selectbox("Remove an item:", [item['title'] for item in st.session_state.watchlist])
        if st.button("Remove"):
            st.session_state.watchlist = [item for item in st.session_state.watchlist if item['title'] != remove_item]
            st.success(f"'{remove_item}' removed!")
        if st.button("Clear Watchlist"):
            st.session_state.watchlist.clear()
            st.success("Watchlist cleared!")

        st.subheader("Your Watchlist")
        for idx, item in enumerate(st.session_state.watchlist, start=1):
            st.write(f"{idx}. {item['title']} ({item['category']})")
        st.download_button("Download Watchlist CSV", pd.DataFrame(st.session_state.watchlist).to_csv(index=False), "watchlist.csv", "text/csv")
    else:
        st.write("Your Watchlist is empty.")

# --------------------- Rate & Review ---------------------
elif section == "Rate & Review":
    st.title("Rate & Review")
    selected_title = st.selectbox("Select Title:", df['title'].dropna().unique())
    rating = st.slider("Rate (1-5):", 1, 5, 3)
    review = st.text_area("Write Review:")

    if "reviews" not in st.session_state:
        st.session_state.reviews = []

    if st.button("Submit Review"):
        if selected_title and review:
            st.session_state.reviews.append({"title": selected_title, "rating": rating, "review": review})
            st.success(f"Review for '{selected_title}' submitted!")
        else:
            st.warning("Select title & write review.")

    st.subheader("User Reviews")
    if st.session_state.reviews:
        for idx, entry in enumerate(st.session_state.reviews, start=1):
            st.write(f"{idx}. *Title:* {entry['title']}")
            st.write(f"Rating: {'⭐'*entry['rating']} ({entry['rating']} stars)")
            st.write(f"Review: {entry['review']}")
            st.write("---")
    else:
        st.write("No reviews yet.")

# --------------------- Actors ---------------------
elif section == "Actors":
    st.title("Actors Analysis")
    st.subheader("Top 10 Actors")
    top_actors = df['cast'].dropna().str.split(', ', expand=True).stack().value_counts().head(10)
    st.bar_chart(top_actors)

    st.subheader("Search Actor")
    actor_name = st.text_input("Enter actor name:")
    if actor_name:
        actor_name = actor_name.strip().lower()
        actor_data = df[df['cast'].str.contains(actor_name, na=False, case=False)]
        if not actor_data.empty:
            st.write(f"Found {len(actor_data)} results for '{actor_name}':")
            st.dataframe(actor_data[['title', 'type', 'country', 'rating', 'description']])
        else:
            st.write("No titles found.")

    st.subheader("Actors Word Cloud")
    actor_text = " ".join(df['cast'].dropna().str.replace(', ',' ').values)
    actor_wordcloud = WordCloud(width=800, height=400, background_color='black', colormap='Blues').generate(actor_text)
    fig, ax = plt.subplots(figsize=(10,5))
    ax.imshow(actor_wordcloud, interpolation='bilinear')
    ax.axis('off')
    st.pyplot(fig)

# --------------------- Advanced Features ---------------------
elif section == "Advanced Features":
    st.title("Advanced Features")

    # Average Ratings
    if "reviews" in st.session_state and st.session_state.reviews:
        review_df = pd.DataFrame(st.session_state.reviews)
        avg_ratings = review_df.groupby("title")["rating"].mean().sort_values(ascending=False)
        st.subheader("Average User Ratings")
        st.bar_chart(avg_ratings.head(10))

    # Actor-Based Recommendations
    st.subheader("Actor-Based Recommendations")
    selected_actor = st.selectbox("Select Actor:", df['cast'].dropna().str.split(', ', expand=True).stack().unique())
    if st.button("Show Actor's Movies"):
        actor_movies = df[df['cast'].str.contains(selected_actor, na=False, case=False)]
        st.dataframe(actor_movies[['title','type','release_year','rating']])

    # Top Rated Movies
    if "reviews" in st.session_state and st.session_state.reviews:
        top_movies = review_df.groupby("title")["rating"].mean().sort_values(ascending=False).head(10)
        st.subheader("Top Rated Movies")
        st.write(top_movies)

    # Genre & Rating Filter
    st.subheader("Genre & Rating Filter")
    genre_selected = st.selectbox("Select Genre", df['listed_in'].str.split(', ', expand=True).stack().unique())
    min_rating = st.slider("Minimum Rating (1-5)", 1, 5, 3)
    filtered_movies = df[df['listed_in'].str.contains(genre_selected, na=False)]
    if "reviews" in st.session_state and st.session_state.reviews:
        filtered_movies = filtered_movies[filtered_movies['title'].isin(review_df[review_df['rating'] >= min_rating]['title'])]
    st.dataframe(filtered_movies[['title','type','rating','country']])

    # Duration Filter
    st.subheader("Filter by Duration")
    min_dur, max_dur = st.slider("Duration (min)", int(df['duration_int'].min()), int(df['duration_int'].max()), (60,180))
    dur_filtered = df[(df['duration_int']>=min_dur) & (df['duration_int']<=max_dur)]
    st.dataframe(dur_filtered[['title','duration','type']])

    # Trending Years
    st.subheader("Trending Years")
    year_counts = df['release_year'].value_counts().sort_index()
    st.bar_chart(year_counts)

    # Word Cloud for Titles
    st.subheader("Most Common Words in Titles")
    title_text = " ".join(df['title'].dropna().values)
    title_wordcloud = WordCloud(width=800,height=400,background_color='white',colormap='viridis').generate(title_text)
    fig, ax = plt.subplots(figsize=(10,5))
    ax.imshow(title_wordcloud,interpolation='bilinear')
    ax.axis('off')
    st.pyplot(fig)

    # Top Directors
    st.subheader("Top Directors")
    top_directors = df['director'].dropna().value_counts().head(10)
    st.bar_chart(top_directors)

    # Recently Added Titles
    st.subheader("Recently Added Titles")
    recent_titles = df.sort_values('release_year',ascending=False).head(10)
    st.dataframe(recent_titles[['title','release_year','type']])

    # Export filtered data
    st.download_button("Download Filtered Data", df.to_csv(index=False), "filtered_netflix_data.csv","text/csv")

# --------------------- Footer ---------------------
st.markdown("---\nData Source: Netflix Titles Dataset")
