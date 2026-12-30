"""Run python code/check_results.py from the downloaded repository."""
import pandas as pd,numpy as np,json
from pathlib import Path
from itertools import combinations
base=Path(__file__).resolve().parents[1]
s=base/'results/semantic_signature'
a=pd.read_csv(base/'data/llm/descriptions/descriptions.csv',keep_default_na=False)
h=pd.read_csv(base/'data/human/descriptions/source_features.csv',keep_default_na=False)
a['config']=a.model+' | T='+a.temperature_label.astype(str)+' | R='+a.reasoning_label.astype(str)
g=a.groupby(['config','perspective']).groups
assert len(g)==272 and all(len(i)==5 for i in g.values())
assert len(list(s.rglob('*.svg')))==len(list(s.rglob('*.csv')))==101
def j(x,y):return len(x&y)/len(x|y) if x|y else np.nan
def mean(v):return np.nanmean(v) if np.isfinite(v).any() else np.nan
def parse(x):return {' '.join(t.casefold().split()) for t in json.loads(x) if t.strip()}
for feature,col,short in [('places','place_names','place'),('entities','named_entities','entity')]:
    A=a[col].map(parse)
    H=h.set_index('comparison_unit')[feature+'_json'].map(parse)
    hh=pd.read_csv(s/'human'/('human_'+feature+'.csv'),index_col=0)
    assert np.allclose(hh,[[j(H[i],H[k]) for k in hh.columns] for i in hh.index],equal_nan=True)
    for f in (s/'llm/cross_perspective_jaccard_index').glob('*.csv'):
        for row in pd.read_csv(f).to_dict('records'):
            v=[j(A[i],A[k]) for i,k in combinations(g[row['configuration'],row['perspective']],2)]
            assert np.isfinite(v).sum()==row['valid_'+short+'_pairs']
            assert np.isclose(mean(v),row[short+'_jaccard'],equal_nan=True)
    import re
    for p in a.perspective.unique():
        file=re.sub('[^a-zA-Z0-9-]+','_',p).strip('_')+'.csv'
        m=pd.read_csv(s/'llm_human/jaccard_index'/feature/file,index_col=0)
        expected=[[mean([j(A[i],H[u]) for i in g[c,p]]) for u in m.columns] for c in m.index]
        assert np.allclose(m,expected,equal_nan=True)
print('101 figure pairs. All Jaccard tables reproduced from the supplied sets.')
