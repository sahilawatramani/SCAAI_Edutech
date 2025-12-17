import os
import time
from firecrawl import Firecrawl
from dotenv import load_dotenv

# Load the API key from your .env file
load_dotenv()
api_key = os.getenv("FIRECRAWL_API_KEY")

if not api_key:
    raise ValueError("FIRECRAWL_API_KEY not found. Make sure it's set in your .env file.")

# Initialize the Firecrawl app
app = Firecrawl(api_key=api_key)

# --- List of TutorialsPoint URLs to scrape ---
tutorialspoint_urls = [
    "https://www.tutorialspoint.com/data_structures_algorithms/data_structures_basics.htm",
    "https://www.tutorialspoint.com/data_structures_algorithms/asymptotic_analysis.htm",
    "https://www.tutorialspoint.com/data_structures_algorithms/array_data_structure.htm",
    "https://www.tutorialspoint.com/data_structures_algorithms/linked_list_algorithms.htm",
    "https://www.tutorialspoint.com/data_structures_algorithms/stack_data_structure.htm",
    "https://www.tutorialspoint.com/data_structures_algorithms/queue_data_structure.htm",
    "https://www.tutorialspoint.com/data_structures_algorithms/binary_search_tree.htm",
    "https://www.tutorialspoint.com/data_structures_algorithms/heap_data_structure.htm",
    "https://www.tutorialspoint.com/data_structures_algorithms/graph_data_structure.htm",
    "https://www.tutorialspoint.com/data_structures_algorithms/bubble_sort_algorithm.htm",
    "https://www.tutorialspoint.com/data_structures_algorithms/selection_sort_algorithm.htm",
    "https://www.tutorialspoint.com/data_structures_algorithms/insertion_sort_algorithm.htm",
    "https://www.tutorialspoint.com/data_structures_algorithms/merge_sort_algorithm.htm",
    "https://www.tutorialspoint.com/data_structures_algorithms/quick_sort_algorithm.htm",
    "https://www.tutorialspoint.com/data_structures_algorithms/linear_search_algorithm.htm",
    "https://www.tutorialspoint.com/data_structures_algorithms/binary_search_algorithm.htm",
    "https://www.tutorialspoint.com/data_structures_algorithms/greedy_algorithms.htm",
    "https://www.tutorialspoint.com/data_structures_algorithms/dynamic_programming.htm"
]

# --- Define a new output directory for this source ---
output_dir = "data/tutorialspoint"
os.makedirs(output_dir, exist_ok=True)
print(f"Starting scraping process for {len(tutorialspoint_urls)} URLs from TutorialsPoint...")

for url in tutorialspoint_urls:
    try:
        scraped_data = app.scrape(url, formats=['markdown'])
        markdown_content = scraped_data.markdown

        if markdown_content:
            # Create a clean filename from the URL
            filename = url.strip('/').split("/")[-1].replace('.htm', '.md')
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