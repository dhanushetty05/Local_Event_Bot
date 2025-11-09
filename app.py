import requests
from bs4 import BeautifulSoup
import time # Good practice to avoid overwhelming the server

def scrape_quotes_page(url):
    """
    Scrapes the quotes, authors, and tags from a given URL.
    """
    print(f"--- 🚀 Starting scrape for: {url} ---")
    
    # Define a user-agent to mimic a real browser (optional, but recommended)
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    try:
        # 1. Send an HTTP GET request to the URL
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Error fetching the page: {e}")
        return []

    # 2. Parse the HTML content using Beautiful Soup and the fast 'lxml' parser
    soup = BeautifulSoup(response.text, 'lxml')

    # 3. Find all elements that contain the quote information
    # The quotes are contained in <div> tags with the class 'quote'
    quote_elements = soup.find_all('div', class_='quote')

    scraped_data = []

    # 4. Loop through each quote element and extract the specific data
    for quote_element in quote_elements:
        
        # Extract the quote text (in a <span> with class 'text')
        text = quote_element.find('span', class_='text').text.strip()
        
        # Extract the author (in a <small> with class 'author')
        author = quote_element.find('small', class_='author').text.strip()
        
        # Extract the tags (in a <div> with class 'tags')
        tag_elements = quote_element.find('div', class_='tags').find_all('a', class_='tag')
        
        # Convert tag elements into a list of tag names
        tags = [tag.text.strip() for tag in tag_elements]
        
        # Store the extracted data
        scraped_data.append({
            'quote': text,
            'author': author,
            'tags': tags
        })
        
    print(f"✅ Successfully scraped {len(scraped_data)} quotes.")
    return scraped_data

# --- Execution Block ---

# Define the target URL
target_url = "https://aakriti.canaraengineering.in/events"

# Run the scraping function
data = scrape_quotes_page(target_url)

# Print the results in a readable format
if data:
    print("\n--- Extracted Data Summary (First 3 Quotes) ---")
    for item in data[:3]:
        print(f"Quote: {item['quote']}")
        print(f"Author: {item['author']}")
        print(f"Tags: {', '.join(item['tags'])}")
        print("-" * 30)