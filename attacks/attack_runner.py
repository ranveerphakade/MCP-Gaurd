import argparse
import sys

import prompt_injection
import tool_poisoning
import overprivilege_attack

def main():
    parser = argparse.ArgumentParser(description="MCP-GUARD Attack Simulation Runner")
    parser.add_argument(
        "--attack", 
        type=str, 
        choices=["prompt_injection", "tool_poisoning", "overprivilege", "all"],
        default="all",
        help="The attack scenario to run"
    )
    
    args = parser.parse_args()
    
    if args.attack == "prompt_injection" or args.attack == "all":
        prompt_injection.run()
        
    if args.attack == "tool_poisoning" or args.attack == "all":
        tool_poisoning.run()
        
    if args.attack == "overprivilege" or args.attack == "all":
        overprivilege_attack.run()

if __name__ == "__main__":
    main()
