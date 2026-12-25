import requests

urls = [
    "https://www.githubstatus.com/api/v2/status.json",
    "https://jsonplaceholder.typicode.com/users",
    "https://api.open-meteo.com/v1/forecast?latitude=6.5&longitude=3.4&current_weather=true",
    "https://httpbin.org/status/200",
    "https://httpbin.org/status/404",
    "https://this-domain-does-not-exist-xyz.com",
]
response = requests.get(url)

def get_url():
    try:
        for url in urls:
            print(f"url:{url},{response.status_code})
