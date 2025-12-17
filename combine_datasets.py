import json

# Add all four of our clean dataset files to this list
input_files = [
    "finetune_dataset_gfg_clean.jsonl",
    "finetune_dataset_programiz_clean.jsonl",
    "finetune_dataset_tutorialspoint_clean.jsonl",
    "finetune_dataset_stackoverflow_clean.jsonl"
]

# The final, master dataset file
output_file = "final_dsa_dataset.jsonl"

total_records = 0

print(f"Combining {len(input_files)} clean files into '{output_file}'...")

with open(output_file, "w", encoding="utf-8") as outfile:
    # Use a set to keep track of instructions to avoid duplicates
    seen_instructions = set()

    for filename in input_files:
        try:
            with open(filename, "r", encoding="utf-8") as infile:
                for line in infile:
                    try:
                        data = json.loads(line)
                        instruction = data.get("instruction")
                        
                        # Only add the record if we haven't seen this instruction before
                        if instruction not in seen_instructions:
                            outfile.write(line)
                            seen_instructions.add(instruction)
                            total_records += 1
                    except json.JSONDecodeError:
                        print(f"Warning: Skipping a malformed line in {filename}")
            print(f"Successfully added records from '{filename}'.")
        except FileNotFoundError:
            print(f"Warning: File '{filename}' not found. Skipping.")

print(f"\n✅ Done! Combined a total of {total_records} unique records into '{output_file}'.")