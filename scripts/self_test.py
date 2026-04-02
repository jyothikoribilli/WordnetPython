#!/usr/bin/env python3
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
if SRC not in sys.path:
    sys.path.insert(0, SRC)

from sap import SAP
from wordnet import WordNet
from outcast import Outcast


def assert_eq(actual, expected, msg):
    if actual != expected:
        raise AssertionError(f"{msg}: expected={expected}, actual={actual}")


def run() -> None:
    graph = [
        [1, 2],  # 0
        [3],     # 1
        [3],     # 2
        [],      # 3
    ]
    sap = SAP(graph)
    assert_eq(sap.length(1, 2), 2, "SAP length(1,2)")
    assert_eq(sap.ancestor(1, 2), 3, "SAP ancestor(1,2)")
    assert_eq(sap.length_subset([0, 1], [2]), 1, "SAP subset length")
    assert_eq(sap.ancestor_subset([0, 1], [2]), 2, "SAP subset ancestor")

    synsets = os.path.join(ROOT, "data", "synsets_sample.txt")
    hypernyms = os.path.join(ROOT, "data", "hypernyms_sample.txt")
    wn = WordNet(synsets, hypernyms)
    assert_eq(wn.is_noun("cat"), True, "is_noun(cat)")
    assert_eq(wn.is_noun("unknown_word"), False, "is_noun(unknown_word)")
    assert_eq(wn.distance("cat", "dog"), 2, "distance(cat,dog)")
    assert_eq(wn.sap("cat", "dog"), "mammal", "sap(cat,dog)")

    outcast = Outcast(wn)
    assert_eq(outcast.outcast(["cat", "dog", "table"]), "table", "outcast")

    print("All self-tests passed.")


if __name__ == "__main__":
    run()
