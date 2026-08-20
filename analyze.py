"""
analyze.py
----------
Database ka data pandas me load karke analysis aur graphs banata hai.
Yeh part resume me "Data Visualization" skill dikhane ke liye important hai.
"""

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

DB_NAME = "books.db"


def load_data():
    """Database se data pandas DataFrame me load karta hai."""
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT * FROM books", conn)
    conn.close()
    return df


def show_summary(df):
    """Basic statistics print karta hai."""
    print("\n--- Summary ---")
    print(f"Total books: {len(df)}")
    print(f"Average price: £{df['price'].mean():.2f}")
    print(f"Highest price: £{df['price'].max():.2f}")
    print(f"Lowest price: £{df['price'].min():.2f}")
    print("\nRating-wise count:")
    print(df["rating"].value_counts().sort_index())


def plot_rating_distribution(df):
    """Rating ka bar chart banata hai."""
    plt.figure(figsize=(7, 5))
    df["rating"].value_counts().sort_index().plot(kind="bar", color="skyblue")
    plt.title("Books by Rating")
    plt.xlabel("Rating (stars)")
    plt.ylabel("Number of Books")
    plt.tight_layout()
    plt.savefig("rating_distribution.png")
    print("Saved: rating_distribution.png")
    plt.close()


def plot_price_distribution(df):
    """Price ka histogram banata hai."""
    plt.figure(figsize=(7, 5))
    plt.hist(df["price"], bins=15, color="lightgreen", edgecolor="black")
    plt.title("Price Distribution")
    plt.xlabel("Price (£)")
    plt.ylabel("Number of Books")
    plt.tight_layout()
    plt.savefig("price_distribution.png")
    print("Saved: price_distribution.png")
    plt.close()


def export_to_csv(df):
    """Data ko CSV file me export karta hai (resume ke liye 'export feature' dikhane ke liye)."""
    df.to_csv("books_data.csv", index=False)
    print("Saved: books_data.csv")


if __name__ == "__main__":
    df = load_data()
    show_summary(df)
    plot_rating_distribution(df)
    plot_price_distribution(df)
    export_to_csv(df)
