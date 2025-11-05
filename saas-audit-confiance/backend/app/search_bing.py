import os, time, requests
from .config import BING_API_KEY

BING_ENDPOINT = 'https://api.bing.microsoft.com/v7.0/search'

def search_bing(query, count=5):
    if not BING_API_KEY:
        raise Exception('BING_API_KEY not configured')
    headers = {'Ocp-Apim-Subscription-Key': BING_API_KEY}
    params = {'q': query, 'count': count}
    r = requests.get(BING_ENDPOINT, headers=headers, params=params, timeout=10)
    r.raise_for_status()
    data = r.json()
    results = []
    for v in data.get('webPages', {}).get('value', [])[:count]:
        results.append({'name': v.get('name'), 'snippet': v.get('snippet'), 'url': v.get('url')})
    return results
