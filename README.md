# Book Recommendation System

## Project Overview

This project is a Book Recommendation System built using Python, Flask, and Machine Learning. It recommends books based on user ratings using both popularity-based and collaborative filtering techniques.

## Features

- Popularity-based book recommendations
- Collaborative filtering recommendation system
- Partial book search
- Autocomplete suggestions
- Top 50 popular books
- Book cover images
- Book not found message
- Responsive Flask web application

## Technologies Used

- Python
- Flask
- Pandas
- NumPy
- Scikit-learn
- HTML
- CSS
- Bootstrap

## Dataset

Dataset: **Book Recommendation Dataset (Kaggle)**

Files used:

- Books.csv
- Ratings.csv
- Users.csv

## How to Run the Project

### Install the required libraries

```bash
pip install -r requirements.txt
```

### Run the project

```bash
python app.py
```

### Open in your browser

```
http://127.0.0.1:5000
```

## Project Structure

```text
Book-Recommendation-System/
│
├── app.py
├── recommender.py
├── requirements.txt
├── README.md
│
├── dataset/
│   ├── Books.csv
│   ├── Ratings.csv
│   └── Users.csv
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

## Output

The application displays:

- Book recommendations
- Book cover images
- Author name
- Average rating
- Number of ratings

## Author

**Padmavathi**