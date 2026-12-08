"""Write one sentence that fixes coding agents to entry.txt."""

import os

LINE = (
    "Never write an API call from memory: "
    "open the real source or docs, copy the exact signature, then call it."
)

def main():
    if len(LINE) < 1 or len(LINE) > 200:
        raise RuntimeError("the sentence has to stay within the allowed length")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
