# DSA LLM Fine-tuning Dataset Generator

A comprehensive data pipeline for creating high-quality, diverse training datasets for fine-tuning Large Language Models (LLMs) on Data Structures and Algorithms (DSA) concepts.

## 🎯 Project Overview

This project scrapes, formats, cleans, and combines DSA educational content from multiple sources to create a robust training dataset with diverse query patterns. The goal is to train LLMs to effectively answer various types of DSA-related questions.

## 📊 Data Sources

- **GeeksforGeeks (GFG)** - Comprehensive DSA tutorials and algorithms
- **Programiz** - Beginner-friendly DSA explanations
- **TutorialsPoint** - Detailed DSA theory and implementations
- **Stack Overflow** - Real-world DSA questions and solutions

## 🚀 Features

- **Multi-source scraping** - Collects DSA content from 4 major educational platforms
- **Diverse query generation** - 12+ different instruction templates per topic to avoid repetitive training patterns
- **Intelligent cleaning** - Removes boilerplate, navigation, ads, and non-educational content
- **Duplicate detection** - Ensures unique entries in the final dataset
- **Quality filtering** - Minimum content length requirements for meaningful responses

## 📁 Project Structure

```
├── scrape_*.py              # Web scrapers for each source
├── format_*.py              # Format scraped data with diverse instructions
├── clean_*.py               # Clean and filter formatted data
├── combine_datasets.py      # Merge all clean datasets
├── data/                    # Raw scraped markdown files
│   ├── gfg/
│   ├── programiz/
│   ├── stackoverflow/
│   └── tutorialspoint/
├── final_dsa_dataset.jsonl  # Final combined training dataset
└── requirements.txt         # Python dependencies
```

## 🛠️ Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd SCAAI_Edutech
```

2. Create and activate virtual environment:
```bash
python -m venv venv
.\venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## 📝 Usage

### Step 1: Scrape Data (Optional - if data/ folder is empty)

```bash
python scrape_gfg.py
python scrape_programiz.py
python scrape_stackoverflow.py
python scrape_tutorialspoint.py
```

### Step 2: Format with Diverse Instructions

```bash
python format_gfg.py
python format_programiz.py
python format_stackoverflow.py
python format_tutorialspoint.py
```

### Step 3: Clean the Data

```bash
python clean_gfg.py
python clean_programiz.py
python clean_stackoverflow.py
python clean_tutorialspoint.py
```

### Step 4: Combine into Final Dataset

```bash
python combine_datasets.py
```

## 🎲 Diverse Query Templates

Each topic generates random instructions from patterns like:

- **Explanatory**: "Explain the concept of {topic}..."
- **Interrogative**: "What is {topic}? Provide a detailed explanation."
- **Application-focused**: "When should you use {topic} in your code?"
- **Complexity-based**: "Explain the time and space complexity considerations..."
- **Comparative**: "Compare {topic} with other similar data structures..."
- **Implementation**: "What is the practical implementation of {topic}?"
- **Optimization**: "How can {topic} be optimized for better performance?"
- **Problem-solving**: "How does {topic} relate to problem-solving in DSA?"

## 📦 Output Format

The final dataset (`final_dsa_dataset.jsonl`) follows the instruction-response format:

```json
{
  "instruction": "Explain the time and space complexity considerations for Binary Search Tree.",
  "response": "# Binary Search Tree\n\nA Binary Search Tree is a node-based binary tree data structure..."
}
```

## 🧹 Data Quality Features

- ✅ Removes navigation menus and footers
- ✅ Filters out login/error pages
- ✅ Strips advertisements and promotional content
- ✅ Eliminates duplicate entries
- ✅ Enforces minimum content length (150-200 characters)
- ✅ Preserves code blocks and formatting

## 📊 Dataset Statistics

After running the pipeline, check your final dataset:

```bash
# Count total entries
python -c "import json; print(sum(1 for _ in open('final_dsa_dataset.jsonl')))"
```
