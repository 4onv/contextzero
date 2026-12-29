"""Run with python3 benchmark.py from the source folder."""
from contextzero import pack_log

for name, lines in [
    ("Retry storm", ["Retrying connection"] * 9999 + ["Timeout after 30s"]),
    ("Mixed", [line for n in range(1000) for line in [f"Job {n}"] + ["Waiting for worker"] * 9]),
    ("Unique", [f"Job {n} completed" for n in range(10000)]),
]:
    raw = "\n".join(lines) + "\n"
    result = pack_log(raw, len(raw))
    assert result.omitted_chars == 0
    assert lines[-1] in result.text
    print(f"{name}: {len(raw):,} to {len(result.text):,} characters ({100*(1-len(result.text)/len(raw)):.2f}% saved)")
