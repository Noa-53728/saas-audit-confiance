import asyncio
from backend.app.scanner import compute_score

def test_compute_score_all_good():
    https = {'ok': True, 'status_code': 200}
    ssl = {'expires': '2099-01-01T00:00:00'}
    mentions = {'sample_results': [{'name':'Good news', 'snippet':'all good'}]}
    score = compute_score([https, ssl, mentions])
    assert score == 100
