#!/usr/bin/env python3
"""
generate_drill.py

A utility to randomly select drills from drills.json for practice.

Features:
- Load structured drills from JSON
- Filter by level (beginner, intermediate, advanced) or drill type
- Random selection
- Display formatted drills to terminal
- Optional logging of completed drills

Usage:
    python generate_drill.py                    # Random drill from all levels
    python generate_drill.py --level beginner   # Random beginner drill
    python generate_drill.py --level intermediate
    python generate_drill.py --level advanced
    python generate_drill.py --type identify_symbols
    python generate_drill.py --count 5          # Generate 5 random drills
    python generate_drill.py --log              # Log completed drills to log.txt
"""

import json
import random
import argparse
from pathlib import Path
from datetime import datetime


def load_drills(json_path: Path) -> list:
    """Load drills from JSON file."""
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data.get('drills', [])


def filter_drills(drills: list, level: str = None, drill_type: str = None) -> list:
    """Filter drills by level and/or type."""
    filtered = drills
    
    if level:
        level_map = {'beginner': 'beginner', 'intermediate': 'intermediate', 'advanced': 'advanced'}
        if level.lower() in level_map:
            filtered = [d for d in filtered if d['level'] == level_map[level.lower()]]
    
    if drill_type:
        filtered = [d for d in filtered if d['type'] == drill_type]
    
    return filtered


def format_drill(drill: dict) -> str:
    """Format a drill for terminal display."""
    output = []
    output.append("=" * 70)
    output.append(f"DRILL: {drill['id']} | Level: {drill['level'].upper()} | Type: {drill['type']}")
    output.append("=" * 70)
    output.append("")
    output.append(f"PROMPT: {drill['prompt']}")
    output.append("")
    output.append(f"EXAMPLE:")
    output.append(f"  {drill['example']}")
    output.append("")
    output.append("YOUR ANSWER:")
    output.append("  " + "_" * 65)
    output.append("")
    output.append("(Press Enter to reveal solution)")
    output.append("")
    
    return "\n".join(output)


def format_solution(drill: dict) -> str:
    """Format the solution for terminal display."""
    output = []
    output.append("-" * 70)
    output.append("SOLUTION:")
    output.append("-" * 70)
    output.append(drill['solution'])
    output.append("=" * 70)
    output.append("")
    
    return "\n".join(output)


def log_drill(drill_id: str, log_path: Path):
    """Log a completed drill with timestamp."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_path, 'a', encoding='utf-8') as f:
        f.write(f"{timestamp} | Completed drill: {drill_id}\n")


def main():
    parser = argparse.ArgumentParser(
        description="Generate random drills for mathematical notation practice"
    )
    parser.add_argument(
        '--level', 
        type=str, 
        choices=['beginner', 'intermediate', 'advanced'],
        help="Filter by difficulty level"
    )
    parser.add_argument(
        '--type',
        type=str,
        choices=['identify_symbols', 'rewrite_words', 'rewrite_pseudocode', 
                 'identify_changing', 'identify_purpose'],
        help="Filter by drill type"
    )
    parser.add_argument(
        '--count',
        type=int,
        default=1,
        help="Number of drills to generate (default: 1)"
    )
    parser.add_argument(
        '--log',
        action='store_true',
        help="Log completed drills to log.txt"
    )
    parser.add_argument(
        '--no-interactive',
        action='store_true',
        help="Show drill and solution together (non-interactive mode)"
    )
    
    args = parser.parse_args()
    
    # Determine paths
    script_dir = Path(__file__).parent.parent
    json_path = script_dir / "drills.json"
    log_path = script_dir / "log.txt"
    
    # Load and filter drills
    try:
        all_drills = load_drills(json_path)
    except FileNotFoundError:
        print(f"ERROR: Could not find drills.json at {json_path}")
        return
    except json.JSONDecodeError:
        print(f"ERROR: Invalid JSON in {json_path}")
        return
    
    filtered_drills = filter_drills(all_drills, level=args.level, drill_type=args.type)
    
    if not filtered_drills:
        print("No drills match the specified filters.")
        return
    
    # Generate drills
    selected_drills = random.sample(filtered_drills, min(args.count, len(filtered_drills)))
    
    for i, drill in enumerate(selected_drills):
        if i > 0:
            print("\n" * 2)
        
        print(format_drill(drill))
        
        if args.no_interactive:
            print(format_solution(drill))
        else:
            input()  # Wait for user to press Enter
            print(format_solution(drill))
        
        if args.log:
            log_drill(drill['id'], log_path)
            print(f"Logged drill {drill['id']} to {log_path}")


if __name__ == "__main__":
    main()
