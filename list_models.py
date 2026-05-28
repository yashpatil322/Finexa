import urllib.request, json

req = urllib.request.Request(
    'https://openrouter.ai/api/v1/models',
    headers={'Authorization': 'your_api_key_here'}
)
data = json.loads(urllib.request.urlopen(req).read())
free = sorted([m['id'] for m in data['data'] if ':free' in m['id']])
with open('free_models.txt', 'w') as f:
    f.write('\n'.join(free))
print(f'Found {len(free)} free models. See free_models.txt')
