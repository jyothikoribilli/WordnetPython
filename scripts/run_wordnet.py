#!/usr/bin/env python3
import argparse
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
if SRC not in sys.path:
    sys.path.insert(0, SRC)

from outcast import Outcast
from wordnet import WordNet


def main() -> None:
    parser = argparse.ArgumentParser(description="Run WordNet assignment in Python")
    parser.add_argument("--synsets", required=True, help="Path to synsets.txt")
    parser.add_argument("--hypernyms", required=True, help="Path to hypernyms.txt")
    parser.add_argument("--noun-a", required=True, help="First noun")
    parser.add_argument("--noun-b", required=True, help="Second noun")
    parser.add_argument(
        "--outcast",
        nargs="*",
        default=[],
        help="List of nouns to compute outcast",
    )
    args = parser.parse_args()

    wn = WordNet(args.synsets, args.hypernyms)
    print(f"is_noun({args.noun_a}) = {wn.is_noun(args.noun_a)}")
    print(f"is_noun({args.noun_b}) = {wn.is_noun(args.noun_b)}")
    print(f"distance({args.noun_a}, {args.noun_b}) = {wn.distance(args.noun_a, args.noun_b)}")
    print(f"sap({args.noun_a}, {args.noun_b}) = {wn.sap(args.noun_a, args.noun_b)}")

    if args.outcast:
        outcast_solver = Outcast(wn)
        print(f"outcast({args.outcast}) = {outcast_solver.outcast(args.outcast)}")


if __name__ == "__main__":
    main()
