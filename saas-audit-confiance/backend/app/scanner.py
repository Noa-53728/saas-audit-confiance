import httpx
from bs4 import BeautifulSoup
import asyncio
import ssl
import socket
from datetime import datetime
from .search_bing import search_bing
from .config import BING_API_KEY

async def fetch(url, timeout=10):
    async with httpx.AsyncClient(timeout=timeout, follow_redirects=True) as client:
        r = await client.get(url)
        return r

async def check_https(domain):
    url = f'https://{domain}'
    try:
        r = await fetch(url)
        title = None
        try:
            soup = BeautifulSoup(r.text, 'html.parser')
            title = soup.title.string if soup.title else None
        except Exception:
            title = None
        return {"ok": True, "status_code": r.status_code, "title": title}
    except Exception as e:
        return {"ok": False, "error": str(e)}

async def check_ssl_expiry(domain):
    try:
        ctx = ssl.create_default_context()
        with ctx.wrap_socket(socket.socket(), server_hostname=domain) as s:
            s.settimeout(5.0)
            s.connect((domain, 443))
            cert = s.getpeercert()
            notAfter = cert.get('notAfter')
            if notAfter:
                exp = datetime.strptime(notAfter, '%b %d %H:%M:%S %Y %Z')
                return {"expires": exp.isoformat()}
    except Exception as e:
        return {"error": str(e)}
    return {"error": "unknown"}

async def search_mentions(domain):
    # Prefer Bing API if available
    if BING_API_KEY:
        try:
            results = search_bing(domain, count=5)
            return {"sample_results": results}
        except Exception as e:
            return {"error": str(e)}
    # fallback: simple scraping of Bing results page (naive)
    try:
        query = f'https://www.bing.com/search?q={domain}'
        r = await fetch(query)
        soup = BeautifulSoup(r.text, 'html.parser')
        results = []
        for li in soup.select('li.b_algo')[:5]:
            h2 = li.find('h2')
            a = h2.find('a') if h2 else None
            title = a.get_text() if a else ''
            snippet = li.find('p').get_text() if li.find('p') else ''
            href = a['href'] if a and a.has_attr('href') else ''
            results.append({'name': title, 'snippet': snippet, 'url': href})
        return {"sample_results": results}
    except Exception as e:
        return {"error": str(e)}

async def run_scan(domain: str):
    tasks = [check_https(domain), check_ssl_expiry(domain), search_mentions(domain)]
    res = await asyncio.gather(*tasks)
    response = {
        "domain": domain,
        "scans": {
            "https": res[0],
            "ssl": res[1],
            "mentions": res[2]
        },
        "score": compute_score(res)
    }
    return response

def compute_score(results):
    score = 100
    https = results[0]
    ssl = results[1]
    mentions = results[2]
    if not https.get('ok'):
        score -= 40
    else:
        status = https.get('status_code', 500)
        if status >= 400:
            score -= 20
    if ssl.get('error'):
        score -= 10
    if mentions.get('sample_results'):
        bad = 0
        for s in mentions['sample_results']:
            text = ''
            if isinstance(s, dict):
                text = (s.get('name','') + ' ' + s.get('snippet','')).lower()
            else:
                text = str(s).lower()
            if any(k in text for k in ['hack','breach','leak','fraud','scam']):
                bad += 10
        score -= bad
    if score < 0:
        score = 0
    return score
