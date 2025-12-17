import os
import json
import re
import random

def generate_diverse_instructions(title, filename):
    """
    Generates diverse instruction templates for Stack Overflow content.
    """
    instructions = [
        f"Answer the following question about Data Structures and Algorithms: {title}",
        f"Help me understand: {title}",
        f"Explain the solution to this DSA problem: {title}",
        f"How would you approach this: {title}?",
        f"What is the best way to solve: {title}?",
        f"Can you clarify this concept: {title}?",
        f"Provide an explanation for: {title}",
        f"Discuss the approach to: {title}",
        f"What are the different ways to handle: {title}?",
        f"Explain the logic behind: {title}",
        f"How do you implement: {title}?",
    ]
    return random.choice(instructions)

def create_finetuning_dataset(source_dir, output_file):
    """
    Reads markdown files from Stack Overflow and converts them into a
    JSONL dataset with diverse instruction templates.
    """
    print(f"Reading markdown files from '{source_dir}'...")
    
    with open(output_file, "w", encoding="utf-8") as outfile:
        for filename in os.listdir(source_dir):
            if filename.endswith(".md"):
                filepath = os.path.join(source_dir, filename)
                with open(filepath, "r", encoding="utf-8") as infile:
                    content = infile.read()
                
                # Find the first H1 heading to use as the question title
                title_match = re.search(r'# (.*)', content)
                title = title_match.group(1) if title_match else filename.replace('_', ' ').replace('.md', '')

                # Generate diverse instruction templates
                instruction = generate_diverse_instructions(title, filename)
                
                data_entry = {
                    "instruction": instruction,
                    "response": content
                }
                
                outfile.write(json.dumps(data_entry) + "\n")

    print(f"✅ Successfully created formatted dataset at '{output_file}'")

# --- Main Execution for Stack Overflow Data ---
source_directory = "data/stackoverflow"
output_filename = "finetune_dataset_stackoverflow.jsonl"

create_finetuning_dataset(source_directory, output_filename)