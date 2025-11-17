import requests
from bs4 import BeautifulSoup

# URL of the news site you want to scrape
URL = "https://www.bbc.com/news"

# Add User-Agent to avoid blocking
headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    print("Fetching webpage...")
    response = requests.get(URL, headers=headers)

    # Check if request succeeded (status code 200)
    if response.status_code != 200:
        print(f"Failed to fetch page. Status code: {response.status_code}")
        exit()

    soup = BeautifulSoup(response.text, "html.parser")

    print("Extracting headlines...")
    # Extract <h2> tags – BBC uses h2 headlines
    headlines = soup.find_all("h2")

    headline_list = []

    for h in headlines:
        text = h.get_text(strip=True)
        if text:
            headline_list.append(text)

    # Save to txt file
    with open("headlines.txt", "w", encoding="utf-8") as file:
        for item in headline_list:
            file.write(item + "\n")

    print("Scraping completed!")
    print("Saved to: headlines.txt")

except Exception as e:
    print("An error occurred:", e)
