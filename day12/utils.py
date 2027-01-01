import requests

def fetch_json(url, params=None):

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        return data

    except requests.exceptions.ConnectionError:
        print("Connection Error!")

    except requests.exceptions.Timeout:
        print("Request Timeout!")

    except requests.exceptions.HTTPError as e:
        print("HTTP Error:", e)

    except requests.exceptions.RequestException as e:
        print("Error:", e)

    except ValueError:
        print("Invalid JSON!")

    return None