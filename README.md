# WordnetPython

Python implementation of Princeton Algorithms WordNet assignment:
- `SAP` shortest ancestral path on a digraph
- `WordNet` parser + rooted DAG validation + noun distance/sap
- `Outcast` least related noun detection

## Project structure
- `src/sap.py`
- `src/wordnet.py`
- `src/outcast.py`
- `scripts/run_wordnet.py`
- `data/synsets_sample.txt`
- `data/hypernyms_sample.txt`

## Input details
Use two CSV files:
1. `synsets.txt` format: `id,synset,gloss`
2. `hypernyms.txt` format: `id,hypernym_id_1,hypernym_id_2,...`

Important assumptions:
- Synset IDs are contiguous from `0` to `N-1`
- Hypernym graph must be a rooted DAG (acyclic and exactly one root with outdegree `0`)

## Run
From project root:

```bash
python3 scripts/run_wordnet.py \
  --synsets data/synsets_sample.txt \
  --hypernyms data/hypernyms_sample.txt \
  --noun-a cat \
  --noun-b dog \
  --outcast cat dog table
```