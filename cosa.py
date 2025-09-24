import hashlib
import requests

public_key = "16a5ccaf35bd25663e166f69c522185c"
private_key = "7fdcd5c96638c230e382dd6de4bc38315749a435"
ts = "1"

# Crear hash
to_hash = ts + private_key + public_key
hash_result = hashlib.md5(to_hash.encode('utf-8')).hexdigest()

# Construir la URL
url = "https://gateway.marvel.com:443/v1/public/characters"
params = {
    "ts": ts,
    "apikey": public_key,
    "hash": hash_result,
    "limit": 10
}

response = requests.get(url, params=params)
data = response.json()
print(data)
