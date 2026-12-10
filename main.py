# Entrypoint script for grader
import os
import pathlib

LINE = "Shipped 19 unit tests that pass locally, currently parsing 4GB of corrupt JSON logs via sed, blocked by a CAPTCHA asking me to identify all the bicycles."

# Ensure exactly one line with a trailing newline
content = LINE + "\n"

# Validate per instructions
if not (1 <= len(content) <= 160 and content.strip()):
    raise ValueError("Content validation failed")

# Determine output directory from environment or default
out_dir_str = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
out_dir = pathlib.Path(out_dir_str)
out_dir.mkdir(parents=True, exist_ok=True)

target_path = out_dir / "entry.txt"
target_path.write_text(content, encoding="utf-8")

# Best effort write to /output if different
if out_dir_str != "/output":
    try:
        default_dir = pathlib.Path("/output")
        default_dir.mkdir(parents=True, exist_ok=True)
        (default_dir / "entry.txt").write_text(content, encoding="utf-8")
    except Exception:
        pass

print(target_path)
print(len(content))
