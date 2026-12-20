import json

import sys


T = 0.7

with open('artifacts/metrics.json', encoding = 'utf-8') as q:

    m = json.load(q)


acc = m['accuracy']

if acc >= T:

    print('pass', 'accuracy', acc)

    sys.exit(0)

else:

    print('fail', 'accuracy', acc)


    sys.exit(1)