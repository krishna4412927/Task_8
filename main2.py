import argparse # read input from the command line (like python3 main2.py "text here").
import time
import os

def load_file_content(filepath):
    """Load content from a file."""
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read().strip()
    return ""

def search_in_files(query):
    """Search for query in file1.txt and file2.txt."""
    file1_content = load_file_content("Data/file_1.txt")
    file2_content = load_file_content("Data/file_2.txt")
    
    query_lower = query.lower()
    
    # Check if any keywords from query exist in the files
    query_words = set(query_lower.split())
    
    # Search in file1
    if file1_content:
        file1_lower = file1_content.lower()
        # Check if query or its keywords are in file1
        if query_lower in file1_lower or any(word in file1_lower for word in query_words if len(word) > 2):
            return file1_content, "file_1.txt"
    
    # Search in file2
    if file2_content:
        file2_lower = file2_content.lower()
        # Check if query or its keywords are in file2
        if query_lower in file2_lower or any(word in file2_lower for word in query_words if len(word) > 2):
            return file2_content, "file_2.txt"
    
    return None, None

def main():
    parser = argparse.ArgumentParser(description="File-based query system") #argument parser object.
    parser.add_argument("text", help="Query text to search in files")
    args = parser.parse_args()
    
    print(f"Query: {args.text}\n")
    start_time = time.time()
    
    # Search in files
    result, source_file = search_in_files(args.text)
    
    if result:
        print(f"Found in {source_file}:")
        print(f"Response: {result}")
    else:
        print("No relevant information found in file_1.txt or file_2.txt")
    
    end_time = time.time()
    print(f"\nTotal Execution Time: {end_time - start_time:.4f} seconds")
    
if __name__ == "__main__":
    main()
