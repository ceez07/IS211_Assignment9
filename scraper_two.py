"""
scraper_two.py

This script loads a Wikipedia table,
parses the page with BeautifulSoup, and prints
World Series champion information.

Link being scraped:
https://en.wikipedia.org/wiki/List_of_World_Series_champions
"""

import requests
from bs4 import BeautifulSoup

# Store the URL in a variable
URL = "https://en.wikipedia.org/wiki/List_of_World_Series_champions"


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

    # Find the table with the World Series results
    target_table = None
    for table in tables:
        text = table.get_text(" ", strip=True)
        if "Winning team" in text and "Losing team" in text and "Series" in text:
            target_table = table
            break

    if target_table is None:
        print("Could not find the World Series table.")
        return

    # Find all rows in the selected table
    rows = target_table.find_all("tr")

    print("World Series Champions")
    print("-" * 90)
    print("Year | Winner | Series Result | Loser")
    print("-" * 90)

    # Loop through each row after the header
    for row in rows[1:]:
        cols = row.find_all(["th", "td"])

        if len(cols) >= 4:
            year = cols[0].get_text(" ", strip=True)
            winner = cols[1].get_text(" ", strip=True)
            series_result = cols[3].get_text(" ", strip=True)
            loser = cols[4].get_text(" ", strip=True) if len(cols) >= 5 else ""

            print(f"{year} | {winner} | {series_result} | {loser}")


if __name__ == "__main__":
    main()