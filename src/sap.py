from collections import deque
from typing import Iterable, List, Sequence, Tuple


class SAP:
    def __init__(self, graph: Sequence[Sequence[int]]) -> None:
        if graph is None:
            raise ValueError("graph must not be None")
        self._graph: List[List[int]] = [list(nei) for nei in graph]
        self._n = len(self._graph)
        for neighbors in self._graph:
            for v in neighbors:
                self._validate_vertex(v)

    def length(self, v: int, w: int) -> int:
        self._validate_vertex(v)
        self._validate_vertex(w)
        length, _ = self._shortest_ancestral_path([v], [w])
        return length

    def ancestor(self, v: int, w: int) -> int:
        self._validate_vertex(v)
        self._validate_vertex(w)
        _, ancestor = self._shortest_ancestral_path([v], [w])
        return ancestor

    def length_subset(self, v: Iterable[int], w: Iterable[int]) -> int:
        left = self._validate_vertices_iterable(v)
        right = self._validate_vertices_iterable(w)
        length, _ = self._shortest_ancestral_path(left, right)
        return length

    def ancestor_subset(self, v: Iterable[int], w: Iterable[int]) -> int:
        left = self._validate_vertices_iterable(v)
        right = self._validate_vertices_iterable(w)
        _, ancestor = self._shortest_ancestral_path(left, right)
        return ancestor

    def _shortest_ancestral_path(
        self, left_sources: Iterable[int], right_sources: Iterable[int]
    ) -> Tuple[int, int]:
        dist_left = self._multi_source_bfs(left_sources)
        dist_right = self._multi_source_bfs(right_sources)

        best_length = float("inf")
        best_ancestor = -1
        for vertex in range(self._n):
            if dist_left[vertex] != -1 and dist_right[vertex] != -1:
                total = dist_left[vertex] + dist_right[vertex]
                if total < best_length:
                    best_length = total
                    best_ancestor = vertex

        if best_ancestor == -1:
            return -1, -1
        return int(best_length), best_ancestor

    def _multi_source_bfs(self, sources: Iterable[int]) -> List[int]:
        dist = [-1] * self._n
        queue: deque[int] = deque()
        for source in sources:
            self._validate_vertex(source)
            if dist[source] == -1:
                dist[source] = 0
                queue.append(source)

        while queue:
            u = queue.popleft()
            for nxt in self._graph[u]:
                if dist[nxt] == -1:
                    dist[nxt] = dist[u] + 1
                    queue.append(nxt)
        return dist

    def _validate_vertex(self, v: int) -> None:
        if not isinstance(v, int):
            raise ValueError("vertex must be int")
        if v < 0 or v >= self._n:
            raise ValueError(f"vertex out of range: {v}")

    def _validate_vertices_iterable(self, vertices: Iterable[int]) -> List[int]:
        if vertices is None:
            raise ValueError("iterable must not be None")
        checked = []
        for v in vertices:
            if v is None:
                raise ValueError("iterable contains None")
            self._validate_vertex(v)
            checked.append(v)
        return checked
