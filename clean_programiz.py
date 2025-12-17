import json
import re

def clean_programiz_markdown(raw_markdown):
    """
    Cleans the raw scraped markdown from Programiz to extract the core article content.
    """
    content = raw_markdown

    # 1. Find the start of the main content (usually the first H1 heading)
    start_match = re.search(r'# .*', content)
    if not start_match:
        return "" # Discard if no proper title is found
    content = content[start_match.start():]

    # 2. Find the end of the article by looking for common footer sections
    end_phrases = [
        "## Recommended Articles",
        "## Recommended Topics",
        "**Also Read:**",
        "Check our DSA course"
    ]
    end_index = len(content)
    for phrase in end_phrases:
        found_index = content.find(phrase)
        if found_index != -1:
            end_index = min(end_index, found_index)
            
    content = content[:end_index]

    # 3. Use regular expressions to remove specific noisy patterns
    patterns_to_remove = [
        r'Table of Contents',
        r'In this article, you will learn.*', # Remove introductory line
        r'!\[.*?\]\(.*?\)',                 # Remove all image markdown tags
        r'View All Examples',
        r'Run Code',
        r'Get Our App'
    ]

    for pattern in patterns_to_remove:
        content = re.sub(pattern, '', content, flags=re.IGNORECASE)

    # 4. Final cleanup of excessive newlines
    cleaned_content = re.sub(r'\n{3,}', '\n\n', content).strip()
    
    return cleaned_content

# --- Main Execution ---
input_filename = "C:\\Users\\Victus\\OneDrive\\Desktop\\SCAAI_Edutech\\finetune_dataset_programiz.jsonl"
output_filename = "finetune_dataset_programiz_clean.jsonl"

print(f"Reading from '{input_filename}' and creating a clean version...")
clean_records_count = 0

try:
    with open(input_filename, "r", encoding="utf-8") as infile, \
         open(output_filename, "w", encoding="utf-8") as outfile:
        
        for line in infile:
            try:
                data = json.loads(line)
                raw_response = data.get("response", "")
                cleaned_response = clean_programiz_markdown(raw_response)
                
                # Quality check: Only keep entries with substantial content
                if cleaned_response and len(cleaned_response) > 150:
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