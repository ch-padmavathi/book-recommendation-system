import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

books = pd.read_csv("dataset/Books.csv", low_memory=False, encoding="latin-1")
ratings = pd.read_csv("dataset/Ratings.csv", encoding="latin-1")

books = books[['ISBN', 'Book-Title', 'Book-Author', 'Image-URL-M']]

books.rename(columns={
    'Book-Title': 'title',
    'Book-Author': 'author',
    'Image-URL-M': 'image_url'
}, inplace=True)

ratings.rename(columns={
    'User-ID': 'user_id',
    'Book-Rating': 'rating'
}, inplace=True)

books.dropna(inplace=True)

ratings_with_books = ratings.merge(books, on="ISBN")

num_rating_df = ratings_with_books.groupby("title").count()["rating"].reset_index()
num_rating_df.rename(columns={"rating": "num_ratings"}, inplace=True)

avg_rating_df = ratings_with_books.groupby("title")["rating"].mean().reset_index()
avg_rating_df.rename(columns={"rating": "avg_rating"}, inplace=True)

popular_df = num_rating_df.merge(avg_rating_df, on="title")
popular_df = popular_df[popular_df["num_ratings"] >= 250]
popular_df = popular_df.sort_values("avg_rating", ascending=False).head(50)
popular_df = popular_df.merge(books, on="title").drop_duplicates("title")
popular_df = popular_df[["title", "author", "image_url", "num_ratings", "avg_rating"]]

active_users = ratings_with_books.groupby("user_id").count()["rating"] > 200
active_users = active_users[active_users].index

filtered_rating = ratings_with_books[ratings_with_books["user_id"].isin(active_users)]

famous_books = filtered_rating.groupby("title").count()["rating"] >= 50
famous_books = famous_books[famous_books].index

final_ratings = filtered_rating[filtered_rating["title"].isin(famous_books)]

pt = final_ratings.pivot_table(
    index="title",
    columns="user_id",
    values="rating"
)

pt.fillna(0, inplace=True)

similarity_scores = cosine_similarity(pt)


def recommend(book_name):
    book_name = book_name.strip().lower()

    matched_books = [
        title for title in pt.index
        if book_name in title.lower()
    ]

    if len(matched_books) == 0:
        return []

    book_name = matched_books[0]

    index = list(pt.index).index(book_name)

    similar_items = sorted(
        list(enumerate(similarity_scores[index])),
        key=lambda x: x[1],
        reverse=True
    )[1:6]

    data = []

    for i in similar_items:
        item = []

        temp_df = books[books["title"] == pt.index[i[0]]]
        temp = temp_df.drop_duplicates("title")

        title = temp["title"].values[0]
        author = temp["author"].values[0]
        image = temp["image_url"].values[0]

        rating_info = popular_df[popular_df["title"] == title]

        if not rating_info.empty:
            avg = round(rating_info["avg_rating"].values[0], 2)
            total = int(rating_info["num_ratings"].values[0])
        else:
            avg = "N/A"
            total = "N/A"

        item.append(title)
        item.append(author)
        item.append(image)
        item.append(avg)
        item.append(total)

        data.append(item)

    return data


book_titles = list(pt.index) 

