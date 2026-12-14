"""cubaf: compact net utility for asn format (python)"""
import sys

def run(args: list[str]) -> int:
    print("cubaf: asn-format ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
