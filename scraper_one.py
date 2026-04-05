"""
scraper_one.py

This script loads a Wikipedia table,
parses the page with BeautifulSoup, and prints
Super Bowl champion information.

Link being scraped:
https://en.wikipedia.org/wiki/List_of_Super_Bowl_champions
"""

import requests
from bs4 import BeautifulSoup

# Store the URL in a variable
URL = "https://en.wikipedia.org/wiki/List_of_Super_Bowl_champions"


def main():
    # Add a User-Agent so Wikipedia allows the request
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    # Send request to the page
    response = requests.get(URL, headers=headers)

    # Check if request worked
    if response.status_code != 200:
        print(f"Failed to retrieve page: {response.status_code}")
        return

    # Parse the HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all Wikipedia tables
    tables = soup.find_all("table", class_="wikitable")

    # We want the table that contains the results columns
    target_table = None
    for table in tables:
        text = table.get_text(" ", strip=True)
        if "Winning team" in text and "Losing team" in text and "Score" in text:
            target_table = table
            break

    if target_table is None:
        print("Could not find the Super Bowl results table.")
        return

    # Find all rows in the selected table
    rows = target_table.find_all("tr")

    print("Super Bowl Champions")
    print("-" * 90)
    print("Game | Date | Winner | Score | Loser")
    print("-" * 90)

    # Loop through each row after the header
    for row in rows[1:]:
        # Use both th and td because the Game column may be in a th tag
        cols = row.find_all(["th", "td"])

        # Make sure the row has enough columns
        if len(cols) >= 5:
            game = cols[0].get_text(" ", strip=True)
            date_text = cols[1].get_text(" ", strip=True)
            winner = cols[2].get_text(" ", strip=True)
            score = cols[3].get_text(" ", strip=True)
            loser = cols[4].get_text(" ", strip=True)

            print(f"{game} | {date_text} | {winner} | {score} | {loser}")


if __name__ == "__main__":
    main()