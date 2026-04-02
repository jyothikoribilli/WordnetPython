from typing import List

from wordnet import WordNet


class Outcast:
    def __init__(self, wordnet: WordNet) -> None:
        if wordnet is None:
            raise ValueError("wordnet must not be None")
        self._wordnet = wordnet

    def outcast(self, nouns: List[str]) -> str:
        if nouns is None or len(nouns) < 2:
            raise ValueError("nouns must contain at least two items")

        max_sum = -1
        outcast_noun = nouns[0]
        for noun_i in nouns:
            total = 0
            for noun_j in nouns:
                total += self._wordnet.distance(noun_i, noun_j)
            if total > max_sum:
                max_sum = total
                outcast_noun = noun_i
        return outcast_noun
