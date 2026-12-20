import json

import os

r = []

with open('eval/eval_cas.jsonl', encoding = 'utf-8') as q:
    
    for a in q:

        a = a.strip()

        if a:

            r.append(json.loads(a))


v = []

iv = []

for b in r:

    if b['input'].strip():
        
        v.append(b)


    else:

        iv.append(b)



os.makedirs('artifacts', exist_ok = True)

with open('artifacts/prepared.json', 'w', encoding = 'utf-8') as q:

    json.dump({'valid': v, 'invalid': iv}, q, ensure_ascii = False)





