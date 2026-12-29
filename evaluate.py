"""Compare rankers on the same labeled cases. Requires only the standard library."""
import json
from retrieval import ROOT, search, passages

def evaluate():
    cases = json.loads((ROOT/'cases.json').read_text(encoding='utf-8'))
    ids = [p['id'] for p in passages()]
    assert len(ids) == len(set(ids)) and all(gold in ids for _,gold in cases)
    print(f'{len(ids)} passages, {len(cases)} synthetic questions, one target passage per question.')
    for mode in ['overlap','bm25']:
        ranks = []
        misses = []
        for q, expected in cases:
            found = [doc['id'] for doc in search(q,mode)]
            rank = found.index(expected)+1 if expected in found else 0
            ranks.append(rank)
            if rank != 1:
                misses.append((q,expected,found))
        n = len(cases)
        print(f'{mode}: Hit@1 {ranks.count(1)}/{n}, Hit@3 {n-ranks.count(0)}/{n}, MRR@3 {sum(1/r for r in ranks if r)/n:.3f}')
        for q,e,got in misses:
            print('  ',q,'| expected:',e,'| found:',got)
if __name__ == '__main__':
    evaluate()
