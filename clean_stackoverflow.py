import json
import re

def clean_stackoverflow_markdown(raw_markdown):
    """
    Cleans the raw scraped markdown from Stack Overflow.
    """
    content = raw_markdown

    # Find the end of the main question/answer block
    end_phrases = [
        "Community wiki",
        "Improve this answer",
        "Follow",
        "edited",
        "answered",
        "asked",
        "Viewed",
        "## Your Answer" # A very definitive end marker
    ]
    end_index = len(content)
    for phrase in end_phrases:
        found_index = content.find(phrase)
        if found_index != -1:
            end_index = min(end_index, found_index)
            
    content = content[:end_index]

    # Remove specific noisy patterns
    patterns_to_remove = [
        r'##### Collectives.*?Learn more about Teams', # Remove the collectives ad block
        r'\d+ votes\n\n\d+ answers\n\n[\d\.]+[km]? views', # Remove stats
        r'\[!\[.*?\]\(.*?\)\]\(.*?\)', # Remove user avatars
    ]

    for pattern in patterns_to_remove:
        content = re.sub(pattern, '', content, flags=re.DOTALL | re.IGNORECASE)

    # Final cleanup of excessive newlines
    cleaned_content = re.sub(r'\n{3,}', '\n\n', content).strip()
    
    return cleaned_content

# --- Main Execution ---
input_filename = "C:\\Users\\Victus\\OneDrive\\Desktop\\SCAAI_Edutech\\finetune_dataset_stackoverflow.jsonl"
output_filename = "finetune_dataset_stackoverflow_clean.jsonl"

print(f"Reading from '{input_filename}' and creating a clean version...")
clean_records_count = 0

try:
    with open(input_filename, "r", encoding="utf-8") as infile, \
         open(output_filename, "w", encoding="utf-8") as outfile:
        
        for line in infile:
            try:
                data = json.loads(line)
                raw_response = data.get("response", "")
                cleaned_response = clean_stackoverflow_markdown(raw_response)
                
                # Quality check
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