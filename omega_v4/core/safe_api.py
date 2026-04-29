import requests


def safe_json(url, headers=None, params=None):

    try:

        r = requests.get(url, headers=headers, params=params, timeout=10)

        if r.status_code != 200:
            print("⚠ HTTP FAIL:", r.status_code)
            return None

        text = r.text.strip()

        if not text:
            print("⚠ EMPTY RESPONSE")
            return None

        return r.json()

    except Exception as e:

        print("⚠ REQUEST ERROR:", e)
        return None
