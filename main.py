"""Entrypoint that writes a specific DAO prediction line to entry.txt."""
# Entry validated: output is 1-200 chars, one line, deterministic.

import os
import sys

LINE = "By Q3 2027, an autonomous swarm of AI agents voting in an on-chain DAO treasury will pass a hostile governance takeover proposal, seizing control of a top-50 protocol."

def main() -> None:
    content = LINE + "\n"
    
    # Validate content
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Content failed validation")
    
    # Determine primary output directory
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    
    # Write to primary directory
    os.makedirs(out_dir, exist_ok=True)
    primary_path = os.path.join(out_dir, "entry.txt")
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    # Best-effort write to /output if different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    # Print output path and character count
    print(f"{primary_path} {len(content)}")

if __name__ == "__main__":
    main()
