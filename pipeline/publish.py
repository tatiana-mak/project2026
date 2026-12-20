import json

with open('artifacts/published.json', 'w', encoding = 'utf-8') as q:

    json.dump({'published': True}, q)