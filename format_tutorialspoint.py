import os
import json
import random

def generate_diverse_instructions(title, filename):
    """
    Generates diverse instruction templates for the same content
    to improve model training variety.
    """
    instructions = [
        f"Explain the concept of {title} in Data Structures and Algorithms.",
        f"What is {title}? Provide a detailed explanation.",
        f"Describe how {title} works and its applications.",
        f"How does {title} relate to problem-solving in DSA?",
        f"Provide examples and use cases for {title}.",
        f"What are the key advantages and disadvantages of {title}?",
        f"Compare {title} with other similar data structures or algorithms.",
        f"When should you use {title} in your code?",
        f"Explain the time and space complexity considerations for {title}.",
        f"What is the practical implementation of {title}?",
        f"How can {title} be optimized for better performance?",
        f"Teach me about {title} with step-by-step examples.",
    ]
    return random.choice(instructions)

def create_finetuning_dataset(source_dir, output_file):
    """
    Reads markdown files from a directory and converts them into a
    JSONL dataset suitable for LLM fine-tuning with diverse instructions.
    """
    print(f"Reading markdown files from '{source_dir}'...")
    
    with open(output_file, "w", encoding="utf-8") as outfile:
        for filename in os.listdir(source_dir):
            if filename.endswith(".md"):
                filepath = os.path.join(source_dir, filename)
                with open(filepath, "r", encoding="utf-8") as infile:
                    content = infile.read()
                
                # Create a title from the filename for a better instruction
                title = filename.replace('_', ' ').replace('.md', '').title()
                
                # Replace common filename abbreviations with full words
                title = title.replace('Dsa ', '').replace('Data Structures Algorithms ', '')

                # Generate diverse instruction templates
                instruction = generate_diverse_instructions(title, filename)
                
                data_entry = {
                    "instruction": instruction,
                    "response": content
                }
                
                outfile.write(json.dumps(data_entry) + "\n")

    print(f"✅ Successfully created fine-tuning dataset at '{output_file}'")

# --- Main Execution for TutorialsPoint Data ---
source_directory = "data/tutorialspoint"
output_filename = "finetune_dataset_tutorialspoint.jsonl"

create_finetuning_dataset(source_directory, output_filename)