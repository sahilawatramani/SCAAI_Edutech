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

# --- Full List of GFG URLs to Scrape ---
gfg_urls = [
    # Introduction & Analysis
    "https://www.geeksforgeeks.org/data-structures/",
    "https://www.geeksforgeeks.org/analysis-of-algorithms/",
    "https://www.geeksforgeeks.org/asymptotic-analysis/",
    "https://www.geeksforgeeks.org/time-complexity-and-space-complexity/",
    
    # Arrays
    "https://www.geeksforgeeks.org/array-data-structure/",
    "https://www.geeksforgeeks.org/array-rotation/",
    "https://www.geeksforgeeks.org/kadanes-algorithm/",
    "https://www.geeksforgeeks.org/find-the-missing-number/",

    # Linked Lists
    "https://www.geeksforgeeks.org/linked-list-data-structure/",
    "https://www.geeksforgeeks.org/doubly-linked-list/",
    "https://www.geeksforgeeks.org/circular-linked-list/",
    "https://www.geeksforgeeks.org/detect-loop-in-a-linked-list/",
    
    # Stacks & Queues
    "https://www.geeksforgeeks.org/stack-data-structure/",
    "https://www.geeksforgeeks.org/queue-data-structure/",
    "https://www.geeksforgeeks.org/the-celebrity-problem/",
    "https://www.geeksforgeeks.org/implement-stack-using-queue/",

    # Trees
    "https://www.geeksforgeeks.org/binary-tree-data-structure/",
    "https://www.geeksforgeeks.org/binary-search-tree-data-structure/",
    "https://www.geeksforgeeks.org/heap-data-structure/",
    "https://www.geeksforgeeks.org/avl-tree-set-1-insertion/",
    "https://www.geeksforgeeks.org/tree-traversals-inorder-preorder-and-postorder/",
    "https://www.geeksforgeeks.org/check-if-a-binary-tree-is-bst-or-not/",

    # Graphs
    "https://www.geeksforgeeks.org/graph-data-structure-and-algorithms/",
    "https://www.geeksforgeeks.org/breadth-first-search-or-bfs-for-a-graph/",
    "https://www.geeksforgeeks.org/depth-first-search-or-dfs-for-a-graph/",
    "https://www.geeksforgeeks.org/dijkstras-shortest-path-algorithm-greedy-algo-7/",
    "https://www.geeksforgeeks.org/kruskals-minimum-spanning-tree-algorithm-greedy-algo-2/",
    "https://www.geeksforgeeks.org/prims-minimum-spanning-tree-mst-greedy-algo-5/",
    
    # Hashing
    "https://www.geeksforgeeks.org/introduction-to-hashing-data-structure-and-algorithm-tutorials/",
    "https://www.geeksforgeeks.org/hashing-set-1-introduction/",
    "https://www.geeksforgeeks.org/hashing-set-2-separate-chaining/",
    "https://www.geeksforgeeks.org/hashing-set-3-open-addressing/",
    
    # Searching & Sorting Algorithms
    "https://www.geeksforgeeks.org/searching-algorithms/",
    "https://www.geeksforgeeks.org/sorting-algorithms/",
    "https://www.geeksforgeeks.org/binary-search/",
    "https://www.geeksforgeeks.org/bubble-sort/",
    "https://www.geeksforgeeks.org/selection-sort/",
    "https://www.geeksforgeeks.org/insertion-sort/",
    "https://www.geeksforgeeks.org/merge-sort/",
    "https://www.geeksforgeeks.org/quick-sort/",
    
    # Greedy Algorithms
    "https://www.geeksforgeeks.org/greedy-algorithms/",
    "https://www.geeksforgeeks.org/activity-selection-problem-greedy-algo-1/",
    "https://www.geeksforgeeks.org/huffman-coding-greedy-algo-3/",
    
    # Dynamic Programming
    "https://www.geeksforgeeks.org/dynamic-programming/",
    "https://www.geeksforgeeks.org/longest-common-subsequence-dp-4/",
    "https://www.geeksforgeeks.org/0-1-knapsack-problem-dp-10/",
    "https://www.geeksforgeeks.org/edit-distance-dp-5/",
    
    # Backtracking
    "https://www.geeksforgeeks.org/backtracking-algorithms/",
    "https://www.geeksforgeeks.org/the-knights-tour-problem-backtracking-1/",
    "https://www.geeksforgeeks.org/rat-in-a-maze-backtracking-2/",
    "https://www.geeksforgeeks.org/n-queen-problem-backtracking-3/"
]

output_dir = "data/gfg"
os.makedirs(output_dir, exist_ok=True)
print(f"Starting full scraping process for {len(gfg_urls)} URLs...")

for url in gfg_urls:
    try:
        scraped_data = app.scrape(url, formats=['markdown'])
        markdown_content = scraped_data.markdown

        if markdown_content:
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
        print("--- Waiting for 6 seconds... ---")
        time.sleep(6)

print("\nFull scraping complete! Your data is in the 'data/gfg' folder.")