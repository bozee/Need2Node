import yaml,sys
d=yaml.safe_load(open(sys.argv[1]))
types=set(d['types']); verbs=d['relationshipVerbs']
allverbs=set(verbs)|{v['inverse'] for v in verbs.values()}
used_types=set(); used_verbs=set(); issues=[]
def L(x): return x if isinstance(x,list) else [x]
for r in d['traceability']:
    for k in [k for k in ("from","to") if k in r]:
        for t in L(r[k]):
            used_types.add(t)
            if t!="*" and t not in types: issues.append(f"{r['id']}: unknown type {t}")
    for v in L(r.get("path",r.get("via"))) if ("path" in r or "via" in r) else []:
        if v not in allverbs: issues.append(f"{r['id']}: unknown verb {v}")
        used_verbs.add(v)
tested=set(t for lv in d['test']['levels'].values() for t in lv['verifies'])
for t in tested-types: issues.append(f"test level: unknown type {t}")
print("Issues:",issues or "none")
print("Types in no rule:",sorted(types-used_types))
print("Types no test level verifies:",sorted(types-tested-{'Test'}))
unused=[v for v,x in verbs.items() if v not in used_verbs and x['inverse'] not in used_verbs]
print("Verbs never used in a rule:",unused)
inv=[x['inverse'] for x in verbs.values()]
print("Duplicate inverses:",[i for i in set(inv) if inv.count(i)>1])
layers={l['id'] for l in d['layers']}
print("Bad layers:",[t for t,v in d['types'].items() if v['layer'] not in layers])
pre=[v['prefix'] for v in d['types'].values()]
print("Duplicate prefixes:",[x for x in set(pre) if pre.count(x)>1])
ids=[r['id'] for r in d['traceability']]
print("Duplicate rule ids:",[x for x in set(ids) if ids.count(x)>1], "| rules:",len(ids))
print("Undefined checks:",[r['check'] for r in d['traceability'] if 'check' in r and r['check'] not in d.get('checks',{})])
print("Rules missing kind:",[r['id'] for r in d['traceability'] if 'kind' not in r])
levels=set(d.get('mutability',{}))
print("Types with missing/unknown mutability:",[t for t,v in d['types'].items() if v.get('mutability') not in levels])
print("Unknown humanOwnedLevels:",[l for l in d['test'].get('humanOwnedLevels',[]) if l not in d['test']['levels']])
