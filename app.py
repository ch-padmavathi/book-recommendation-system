from flask import Flask, render_template, request
from recommender import popular_df, recommend, book_titles

app = Flask(__name__)

@app.route("/")
def home():
    popular_books = popular_df.values.tolist()

    return render_template(
        "index.html",
        popular_books=popular_books,
        book_titles=book_titles
    )

@app.route("/recommend", methods=["POST"])
def recommend_books():
    book_name = request.form.get("book_name")
    recommended_books = recommend(book_name)
    popular_books = popular_df.values.tolist()

    return render_template(
        "index.html",
        popular_books=popular_books,
        recommended_books=recommended_books,
        book_name=book_name,
        book_titles=book_titles
    )

if __name__ == "__main__":
    app.run(debug=True)

