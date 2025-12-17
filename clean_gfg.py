import json
import re

def clean_gfg_markdown(raw_markdown):
    """
    Cleans raw GeeksforGeeks markdown by removing known boilerplate,
    navigation, and other non-article text.
    """
    # Discard entries that are clearly error or login pages
    if "Whoops, that page is gone" in raw_markdown or "# Log in" in raw_markdown:
        return ""

    content = raw_markdown

    # 1. Isolate the main content block more reliably.
    # We'll find the main H1 title and a definitive end-of-article marker.
    start_match = re.search(r'\n# .*', content)
    if start_match:
        content = content[start_match.start():]
    else:
        # If no H1 is found, it might be a broken page, so we discard it.
        return ""

    end_phrases = ["### Problems based on", "### Related Articles", "## Explore", "Instream Video Player", "Quick Links"]
    end_index = len(content)
    for phrase in end_phrases:
        found_index = content.find(phrase)
        if found_index != -1:
            end_index = min(end_index, found_index)
            
    content = content[:end_index]

    # 2. Remove known junk patterns from the remaining content
    patterns_to_remove = [
        r'(\[- \[.*?\]\(.*?\)\n)+',          # Top navigation links
        r'Sign In',
        r'\[Open In App\]\(.*?\)',
        r'Last Updated :.*',
        r'Comments',
        r'Improve',
        r'Suggest changes',
        r'\d+ Likes',
        r'Like Article',
        r'Like',
        r'Report',
        r'\[Try it on GfG Practice.*?\]\(.*?\)', # "Try it on GfG" links
        r'Loading Playground...',
        r'JavaPythonC#JavaScript',           # Language switchers
        r'!\[.*?\]\(.*?\)',                    # All image markdown tags
        r'PreviousPauseNext\d+ / \d+',        # Image carousel text
    ]

    for pattern in patterns_to_remove:
        content = re.sub(pattern, '', content, flags=re.IGNORECASE)
    
    # 3. Specific cleanup for code block headers that are messy
    content = re.sub(r'C\+\+`\n`', '```cpp\n', content)
    content = re.sub(r'Java`\n`', '```java\n', content)
    content = re.sub(r'Python`\n`', '```python\n', content)
    
    # 4. Final cleanup of excessive newlines
    cleaned_content = re.sub(r'\n{3,}', '\n\n', content).strip()
    
    return cleaned_content

# --- Main Execution ---
input_filename = "C:\\Users\\Victus\\OneDrive\\Desktop\\SCAAI_Edutech\\finetune_dataset.jsonl"
output_filename = "finetune_dataset_clean.jsonl"

print(f"Reading from '{input_filename}' and creating a cleaner version...")
clean_records_count = 0

try:
    with open(input_filename, "r", encoding="utf-8") as infile, \
         open(output_filename, "w", encoding="utf-8") as outfile:
        
        for line in infile:
            try:
                data = json.loads(line)
                raw_response = data.get("response", "")
                cleaned_response = clean_gfg_markdown(raw_response)
                
                # QUALITY CHECK: Only keep entries that are a reasonable length
                if cleaned_response and len(cleaned_response) > 200:
                    new_data_entry = {
                        "instruction": data.get("instruction"),
                        "response": cleaned_response
                    }
                    outfile.write(json.dumps(new_data_entry) + "\n")
                    clean_records_count += 1
            except json.JSONDecodeError:
                print(f"Warning: Skipping a malformed line in {input_filename}")

    print(f"✅ Successfully created clean dataset at '{output_filename}' with {clean_records_count} high-quality records.")

except FileNotFoundError:
    print(f"Error: The input file '{input_filename}' was not found. Please make sure it exists.")