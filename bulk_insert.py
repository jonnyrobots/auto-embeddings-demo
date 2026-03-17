# /// script
# requires-python = ">=3.10"
# dependencies = ["pymongo"]
# ///

import os
import json
from pymongo import MongoClient
from datetime import datetime

# --- Configuration ---
TRANSCRIPTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sales_transcripts")
MONGO_URI = "mongodb://localhost:27099/?directConnection=true"
DB_NAME = "sales"
COLLECTION_NAME = "transcripts"
BATCH_SIZE = 50

def parse_transcript(filepath):
    """
    Reads a transcript file and returns a document dict.
    Adjust this function to match your file format.
    """
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    filename = os.path.basename(filepath)
    name, _ = os.path.splitext(filename)

    return {
        "call_id": name,
        "date": datetime.fromtimestamp(os.path.getmtime(filepath)).strftime("%Y-%m-%d"),
        "rep_name": "",
        "customer": "",
        "transcript": text,
        "source_file": filename,
    }

def main():
    client = MongoClient(MONGO_URI)
    db = client[DB_NAME]
    col = db[COLLECTION_NAME]

    files = [
        os.path.join(TRANSCRIPTS_DIR, f)
        for f in os.listdir(TRANSCRIPTS_DIR)
        if f.endswith(".txt")
    ]

    print(f"Found {len(files)} transcript files.")

    inserted = 0
    for i in range(0, len(files), BATCH_SIZE):
        batch_files = files[i : i + BATCH_SIZE]
        docs = []
        for fp in batch_files:
            try:
                docs.append(parse_transcript(fp))
            except Exception as e:
                print(f"  Skipping {fp}: {e}")

        if docs:
            result = col.insert_many(docs)
            inserted += len(result.inserted_ids)
            print(f"  Batch {i // BATCH_SIZE + 1}: inserted {len(result.inserted_ids)} docs ({inserted}/{len(files)} total)")

    print(f"\nDone! Inserted {inserted} documents into {DB_NAME}.{COLLECTION_NAME}")
    client.close()

if __name__ == "__main__":
    main()