import os
import time
import requests
from bs4 import BeautifulSoup
from firecrawl import Firecrawl
from dotenv import load_dotenv
import re

# Load the API key from your .env file
load_dotenv()
api_key = os.getenv("FIRECRAWL_API_KEY")

if not api_key:
    raise ValueError("FIRECRAWL_API_KEY not found. Make sure it's set in your .env file.")

# Initialize the Firecrawl app
app = Firecrawl(api_key=api_key)

def get_question_links(tag_url):
    """Visits a Stack Overflow tag page and extracts links to the top questions."""
    links = []
    try:
        print(f"Fetching question links from: {tag_url}")
        response = requests.get(tag_url, headers={'User-Agent': 'Mozilla/5.0'})
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # --- THIS IS THE CORRECTED LINE ---
        # Updated the class to match the current Stack Overflow HTML structure
        question_summaries = soup.find_all('h3', class_='s-post-summary--content-title')
        
        for summary in question_summaries:
            a_tag = summary.find('a', class_='s-link')
            if a_tag and a_tag.has_attr('href'):
                links.append("https://stackoverflow.com" + a_tag['href'])
    except Exception as e:
        print(f"❌ Could not fetch links from {tag_url}: {e}")
    return links

# --- Expanded List of Stack Overflow tag pages to visit ---
stackoverflow_tag_pages = [
    "https://stackoverflow.com/questions/tagged/data-structures?sort=votes&pageSize=50",
    "https://stackoverflow.com/questions/tagged/algorithm?sort=votes&pageSize=50",
    "https://stackoverflow.com/questions/tagged/arrays?sort=votes&pageSize=50",
    "https://stackoverflow.com/questions/tagged/linked-list?sort=votes&pageSize=50",
    "https://stackoverflow.com/questions/tagged/stack?sort=votes&pageSize=50",
    "https://stackoverflow.com/questions/tagged/queue?sort=votes&pageSize=50",
    "https://stackoverflow.com/questions/tagged/sorting?sort=votes&pageSize=50",
    "https://stackoverflow.com/questions/tagged/binary-tree?sort=votes&pageSize=50",
    "https://stackoverflow.com/questions/tagged/graph?sort=votes&pageSize=50",
    "https://stackoverflow.com/questions/tagged/dynamic-programming?sort=votes&pageSize=50",
    "https://stackoverflow.com/questions/tagged/hashing?sort=votes&pageSize=50",
    "https://stackoverflow.com/questions/tagged/recursion?sort=votes&pageSize=50"
]

# --- Output directory ---
output_dir = "data/stackoverflow"
os.makedirs(output_dir, exist_ok=True)
print("Starting expanded scrape process for Stack Overflow...")

all_question_links = []
for tag_page in stackoverflow_tag_pages:
    all_question_links.extend(get_question_links(tag_page))
    time.sleep(2)

print(f"\nFound {len(all_question_links)} unique question links. Now scraping content...")

for url in all_question_links:
    try:
        scraped_data = app.scrape(url, formats=['markdown'])
        markdown_content = scraped_data.markdown

        if markdown_content:
            filename = url.split('/')[4] + ".md"
            filepath = os.path.join(output_dir, filename)
            
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(markdown_content)
            print(f"✅ Successfully saved: {filename}")
        else:
            print(f"⚠️ Warning: No markdown content found for {url}.")

    except Exception as e:
        print(f"❌ Error scraping {url}: {e}")
    
    finally:
        print("--- Waiting for 6 seconds... ---")
        time.sleep(6)

print(f"\nScraping complete! Check the '{output_dir}' folder.")