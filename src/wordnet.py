from __future__ import annotations

from collections import defaultdict
from typing import Dict, Iterable, List, Set

from sap import SAP


class WordNet:
    def __init__(self, synsets_file: str, hypernyms_file: str) -> None:
        if synsets_file is None or hypernyms_file is None:
            raise ValueError("input files must not be None")

        self._id_to_synset: Dict[int, str] = {}
        self._noun_to_ids: Dict[str, Set[int]] = defaultdict(set)
        self._read_synsets(synsets_file)

        graph = [[] for _ in range(len(self._id_to_synset))]
        self._read_hypernyms(hypernyms_file, graph)
        self._validate_rooted_dag(graph)
        self._sap = SAP(graph)

    def nouns(self) -> Iterable[str]:
        return self._noun_to_ids.keys()

    def is_noun(self, word: str) -> bool:
        if word is None:
            raise ValueError("word must not be None")
        return word in self._noun_to_ids

    def distance(self, noun_a: str, noun_b: str) -> int:
        ids_a, ids_b = self._validate_nouns(noun_a, noun_b)
        return self._sap.length_subset(ids_a, ids_b)

    def sap(self, noun_a: str, noun_b: str) -> str:
        ids_a, ids_b = self._validate_nouns(noun_a, noun_b)
        ancestor = self._sap.ancestor_subset(ids_a, ids_b)
        if ancestor == -1:
            return ""
        return self._id_to_synset[ancestor]

    def _read_synsets(self, synsets_file: str) -> None:
        with open(synsets_file, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(",", 2)
                if len(parts) < 2:
                    continue
                synset_id = int(parts[0])
                synset = parts[1]
                self._id_to_synset[synset_id] = synset
                for noun in synset.split(" "):
                    self._noun_to_ids[noun].add(synset_id)

        # Ensure IDs are contiguous from 0..N-1 as in assignment format.
        n = len(self._id_to_synset)
        for i in range(n):
            if i not in self._id_to_synset:
                raise ValueError("synset IDs must be contiguous 0..N-1")

    def _read_hypernyms(self, hypernyms_file: str, graph: List[List[int]]) -> None:
        n = len(graph)
        with open(hypernyms_file, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(",")
                src = int(parts[0])
                if src < 0 or src >= n:
                    raise ValueError(f"hypernym source out of range: {src}")
                for item in parts[1:]:
                    dst = int(item)
                    if dst < 0 or dst >= n:
                        raise ValueError(f"hypernym destination out of range: {dst}")
                    graph[src].append(dst)

    def _validate_rooted_dag(self, graph: List[List[int]]) -> None:
        if self._has_cycle(graph):
            raise ValueError("input graph is not a DAG")
        roots = sum(1 for adj in graph if len(adj) == 0)
        if roots != 1:
            raise ValueError("input graph is not rooted DAG")

    def _has_cycle(self, graph: List[List[int]]) -> bool:
        n = len(graph)
        color = [0] * n

        def dfs(u: int) -> bool:
            color[u] = 1
            for v in graph[u]:
                if color[v] == 1:
                    return True
                if color[v] == 0 and dfs(v):
                    return True
            color[u] = 2
            return False

        for node in range(n):
            if color[node] == 0 and dfs(node):
                return True
        return False

    def _validate_nouns(self, noun_a: str, noun_b: str) -> tuple[Set[int], Set[int]]:
        if noun_a is None or noun_b is None:
            raise ValueError("nouns must not be None")
        if noun_a not in self._noun_to_ids or noun_b not in self._noun_to_ids:
            raise ValueError("noun not in WordNet")
        return self._noun_to_ids[noun_a], self._noun_to_ids[noun_b]
