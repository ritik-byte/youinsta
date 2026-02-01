import requests

url = "https://quick-spies-go.loca.lt"
print(f"Checking {url}...")
try:
    response = requests.get(url)
    print(f"Status: {response.status_code}")
    print(f"Content Start: {response.text[:200]}")
    
    if "Bypass-Tunnel" in response.text or "localtunnel" in response.text:
        print("\nACTION REQUIRED: This is the localtunnel warning page.")
    elif "YouInsta" in response.text:
        print("\nSUCCESS: API is directly accessible.")
except Exception as e:
    print(f"Error: {e}")
