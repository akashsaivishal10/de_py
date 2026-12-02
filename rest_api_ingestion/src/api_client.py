import requests
import os
import json
url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    data = response.json()

    os.makedirs("data/raw",exist_ok=True)
    file_path = "data/raw/users.json"
    
    with open(file_path,"w",encoding="utf-8")as file:
        json.dump(data,file,indent=4,ensure_ascii=False) 
    print("Data successfully saved!")
    print("File Path:", file_path)
except requests.exceptions.RequestException as e:
    print("api request failed", e)
except (OSError, TypeError, ValueError) as e:
    print("File or JSON processing error:", e)

