"""
Stake Engine Exporter - Convert our Math SDK output to Stake format

Generates:
- index.json - Mode configuration
- lookUpTable_base.csv - ID, probability, payout
- books_base.jsonl.zst - Compressed books (zStandard)
"""

import csv
import json
import os
import sys
from pathlib import Path
from collections import defaultdict
from typing import List, Dict, Tuple
from game_config import config

# Check for zstandard
try:
    import zstandard as zstd
    HAS_ZSTD = True
except ImportError:
    HAS_ZSTD = False
    print("⚠️  zstandard not installed. Run: pip install zstandard")
    print("   Will generate uncompressed .jsonl file instead")


def load_books(filepath: Path) -> List[Dict]:
    """Load books from JSON file"""
    with open(filepath, 'r') as f:
        return json.load(f)


def calculate_probability_weights(books: List[Dict]) -> List[Tuple[int, int, int]]:
    """
    Calculate probability weights for lookup table.
    
    Stake uses uint64 probabilities. We scale based on total count.
    
    Returns: List of (id, probability_weight, payout_multiplier_int)
    """
    # Group books by payoutMultiplier (rounded to avoid floating point issues)
    payout_groups: Dict[int, List[Dict]] = defaultdict(list)
    
    for book in books:
        # Convert payout to integer (multiply by 100 for 2 decimal places)
        payout_int = int(round(book["payoutMultiplier"] * 100))
        payout_groups[payout_int].append(book)
    
    # Calculate probability weight for each unique payout
    # Use large number for precision (Stake uses ~10^11 scale)
    PROBABILITY_SCALE = 10**11
    total_books = len(books)
    
    lookup_entries = []
    
    for payout_int, group_books in sorted(payout_groups.items()):
        count = len(group_books)
        probability_weight = int((count / total_books) * PROBABILITY_SCALE)
        
        # Use first book's ID as representative
        book_id = group_books[0]["id"]
        
        lookup_entries.append((book_id, probability_weight, payout_int))
    
    return lookup_entries


def generate_lookup_csv(books: List[Dict], output_path: Path):
    """Generate lookUpTable CSV in Stake format"""
    
    print("Generating lookup table...")
    
    PROBABILITY_SCALE = 10**11
    total_books = len(books)
    
    entries = []
    
    # Create one CSV row for EVERY book (not just unique payouts)
    for book in books:
        book_id = book["id"]
        payout_int = int(round(book["payoutMultiplier"] * 100))
        # Each book has equal probability weight
        probability_weight = int(PROBABILITY_SCALE / total_books)
        
        entries.append([book_id, probability_weight, payout_int])
    
    # Write CSV
    with open(output_path, 'w', newline='') as f:
        writer = csv.writer(f)
        for entry in entries:
            writer.writerow(entry)
    
    print(f"  ✅ Created {output_path} ({len(entries)} books)")
    return entries


def generate_books_jsonl(books: List[Dict], output_path: Path):
    """Generate books in JSONL format (optionally compressed)"""
    
    print("Generating books JSONL...")
    
    # Convert books to Stake format
    stake_books = []
    for book in books:
        # Convert payoutMultiplier to integer (multiply by 100)
        stake_book = {
            "id": book["id"],
            "events": book["events"],
            "payoutMultiplier": int(round(book["payoutMultiplier"] * 100)),
        }
        stake_books.append(stake_book)
    
    # Write JSONL
    jsonl_path = output_path.with_suffix('.jsonl')
    with open(jsonl_path, 'w') as f:
        for book in stake_books:
            f.write(json.dumps(book, separators=(',', ':')) + '\n')
    
    print(f"  ✅ Created {jsonl_path}")
    
    # Compress with zstd if available
    if HAS_ZSTD:
        zst_path = output_path.with_suffix('.jsonl.zst')
        
        cctx = zstd.ZstdCompressor(level=19)
        
        with open(jsonl_path, 'rb') as f_in:
            with open(zst_path, 'wb') as f_out:
                cctx.copy_stream(f_in, f_out)
        
        # Get compression stats
        original_size = jsonl_path.stat().st_size
        compressed_size = zst_path.stat().st_size
        ratio = (1 - compressed_size / original_size) * 100
        
        print(f"  ✅ Compressed to {zst_path}")
        print(f"     Original: {original_size:,} bytes")
        print(f"     Compressed: {compressed_size:,} bytes ({ratio:.1f}% reduction)")
        
        # Remove uncompressed file
        jsonl_path.unlink()
        
        return zst_path
    else:
        return jsonl_path


def generate_index_json(output_path: Path, events_file: str, weights_file: str):
    """Generate index.json for Stake"""
    
    print("Generating index.json...")
    
    index = {
        "modes": [
            {
                "name": "base",
                "cost": 1.0,  # Base game cost multiplier
                "events": events_file,
                "weights": weights_file,
            }
        ]
    }
    
    with open(output_path, 'w') as f:
        json.dump(index, f, indent=2)
    
    print(f"  ✅ Created {output_path}")


def export_for_stake(books_path: Path = None, output_dir: Path = None, num_books: int = 100000):
    """
    Export Math SDK to Stake Engine format.
    
    If books_path is None, generates new books.
    """
    
    print("\n" + "=" * 60)
    print("STAKE ENGINE MATH EXPORTER")
    print("=" * 60)
    
    # Setup paths
    if output_dir is None:
        output_dir = config.output_dir / "stake_export"
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Load or generate books
    if books_path and books_path.exists():
        print(f"Loading books from {books_path}...")
        books = load_books(books_path)
    else:
        print(f"Generating {num_books:,} books for Stake export...")
        from book_generator import generate_books
        books = generate_books(num_books)
    
    print(f"Processing {len(books):,} books...")
    
    # Generate Stake files
    events_file = "books_base.jsonl.zst" if HAS_ZSTD else "books_base.jsonl"
    weights_file = "lookUpTable_base.csv"
    
    # 1. Lookup table
    generate_lookup_csv(books, output_dir / weights_file)
    
    # 2. Books JSONL (compressed)
    books_output = generate_books_jsonl(books, output_dir / "books_base")
    events_file = books_output.name
    
    # 3. Index JSON
    generate_index_json(output_dir / "index.json", events_file, weights_file)
    
    # Summary
    print("\n" + "=" * 60)
    print("EXPORT COMPLETE!")
    print("=" * 60)
    print(f"Output directory: {output_dir}")
    print("\nFiles created:")
    for f in sorted(output_dir.iterdir()):
        size = f.stat().st_size
        print(f"  • {f.name} ({size:,} bytes)")
    
    print("\n📤 Upload this folder to Stake Engine → Math → Import")
    print("=" * 60)
    
    return output_dir


if __name__ == "__main__":
    # Check if we have existing books
    books_path = config.output_dir / "books.json"
    
    if books_path.exists():
        print(f"Found existing books at {books_path}")
        export_for_stake(books_path)
    else:
        print("No existing books found, generating new ones...")
        export_for_stake(num_books=100000)
