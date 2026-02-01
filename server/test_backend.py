import requests
import time
import os

def test_download():
    url = "http://127.0.0.1:8000/api/download"
    # A short video for testing
    payload = {"url": "https://youtu.be/lIH4Gp9EEfU?si=nUS0vwb6xAsuhHGA"} 
    
    print(f"Sending request to {url} with payload {payload}")
    try:
        response = requests.post(url, json=payload)
        if response.status_code != 200:
            print(f"Server Error: {response.text}")
        response.raise_for_status()
        data = response.json()
        print("Response:", data)
        
        if data.get("status") == "success":
            print("Download reported success!")
            download_url = data.get("download_url")
            # Convert relative URL to local path to check existence
            # download_url is like /downloads/uuid.mp4
            filename = download_url.split("/")[-1]
            local_path = os.path.join("downloads", filename)
            
            if os.path.exists(local_path):
                print(f"File verified on disk: {local_path}")
            else:
                print(f"File NOT found on disk: {local_path}")
        else:
            print("Download status not success")
            
    except Exception as e:
        print(f"Request failed: {e}")

if __name__ == "__main__":
    # Wait a bit for server to ensure it is up if running in parallel (though we will start server first)
    time.sleep(2) 
    test_download()
