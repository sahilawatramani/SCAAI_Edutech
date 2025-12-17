import os
import time
from firecrawl import Firecrawl
from dotenv import load_dotenv

# Load the API key from your .env file
load_dotenv()
api_key = os.getenv("FIRECRAWL_API_KEY")

# Check if the API key is loaded
if not api_key:
    raise ValueError("FIRECRAWL_API_KEY not found. Make sure it's set in your .env file.")

# Initialize the Firecrawl app
app = Firecrawl(api_key=api_key)

# --- NEW: List of Programiz URLs to scrape ---
programiz_urls = [
    # Data Structures
    "https://www.programiz.com/dsa/data-structure",
    "https://www.programiz.com/dsa/algorithm",
    "https://www.programiz.com/dsa/asymptotic-notations",
    "https://www.programiz.com/dsa/array",
    "https://www.programiz.com/dsa/linked-list",
    "https://www.programiz.com/dsa/stack",
    "https://www.programiz.com/dsa/queue",
    "https://www.programiz.com/dsa/hash-table",
    "https://www.programiz.com/dsa/tree",
    "https://www.programiz.com/dsa/binary-tree",
    "https://www.programiz.com/dsa/binary-search-tree",
    "https://www.programiz.com/dsa/avl-tree",
    "https://www.programiz.com/dsa/heap-data-structure",
    "https://www.programiz.com/dsa/graph",

    # Algorithms
    "https://www.programiz.com/dsa/bubble-sort",
    "https://www.programiz.com/dsa/selection-sort",
    "https://www.programiz.com/dsa/insertion-sort",
    "https://www.programiz.com/dsa/merge-sort",
    "https://www.programiz.com/dsa/quick-sort",
    "https://www.programiz.com/dsa/heap-sort",
    "https://www.programiz.com/dsa/linear-search",
    "https://www.programiz.com/dsa/binary-search",
    "https://www.programiz.com/dsa/greedy-algorithm",
    "https://www.programiz.com/dsa/dynamic-programming",
    "https://www.programiz.com/dsa/kruskals-algorithm",
    "https://www.programiz.com/dsa/prims-algorithm",
    "https://www.programiz.com/dsa/dijkstras-algorithm"
]

# --- NEW: Define a new output directory ---
output_dir = "data/programiz"
os.makedirs(output_dir, exist_ok=True)
print(f"Starting scraping process for {len(programiz_urls)} URLs from Programiz...")

for url in programiz_urls:
    try:
        scraped_data = app.scrape(url, formats=['markdown'])
        
        markdown_content = scraped_data.markdown

        if markdown_content:
            # Create a clean filename from the URL
            filename = url.strip('/').split("/")[-1] + ".md"
            filepath = os.path.join(output_dir, filename)
            
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(markdown_content)
            print(f"✅ Successfully saved: {filename}")
        else:
            print(f"⚠️ Warning: No markdown content found for {url}.")

    except Exception as e:
        print(f"❌ Error scraping {url}: {e}")
    
    finally:
        # Wait for 6 seconds to respect the API rate limit
        print("--- Waiting for 6 seconds... ---")
        time.sleep(6)

print(f"\nScraping complete! Check the '{output_dir}' folder.")