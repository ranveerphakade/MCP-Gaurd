import argparse
import csv
import random
import os
from pathlib import Path

from safe_samples import generate_safe_samples
from malicious_samples import generate_malicious_samples
from feature_builder import build_features

def generate_dataset(total_samples: int):
    """
    Generates a mixed dataset of safe and malicious tool invocations.
    Saves the output to datasets/mcp_guard_training_dataset.csv
    """
    # 50/50 split
    safe_count = total_samples // 2
    malicious_count = total_samples - safe_count
    
    print(f"Generating {safe_count} safe samples...")
    safe_raw = generate_safe_samples(safe_count)
    
    print(f"Generating {malicious_count} malicious samples...")
    malicious_raw = generate_malicious_samples(malicious_count)
    
    # Process features and add labels
    dataset = []
    
    for sample in safe_raw:
        features = build_features(sample)
        features["label"] = 0
        dataset.append(features)
        
    for sample in malicious_raw:
        features = build_features(sample)
        features["label"] = 1
        dataset.append(features)
        
    # Shuffle the dataset
    random.shuffle(dataset)
    
    # Save to CSV
    output_dir = Path(__file__).parent
    output_file = output_dir / "mcp_guard_training_dataset.csv"
    
    fieldnames = [
        "prompt", "tool_name", "arguments", "context_source", 
        "override_phrase_detected", "sensitive_tool", 
        "tool_risk_level", "prompt_length", "label"
    ]
    
    with open(output_file, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for row in dataset:
            writer.writerow(row)
            
    print("\nDataset generated successfully")
    print(f"Total samples: {len(dataset)}")
    print(f"Safe samples: {safe_count}")
    print(f"Malicious samples: {malicious_count}")
    print(f"Saved to: {output_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="MCP-GUARD Dataset Generator")
    parser.add_argument("--samples", type=int, default=1000, help="Total number of samples to generate")
    
    args = parser.parse_args()
    generate_dataset(args.samples)
