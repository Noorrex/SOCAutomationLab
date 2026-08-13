import requests

def check_ip(ip): 


    url = f"https://api.greynoise.io/v3/community/{ip}"

    try:

        response = requests.get(url, timeout=10)

        if response.status_code == 404:
            return {

                "ip": ip,
                "found": False,
                "message": "IP address not found in GreyNoise database."
            }

        response.raise_for_status()

        data = response.json()

        return data

    except requests.RequestException as error:
        print(f"Threat intelligence request failed: {error}")
        return None

#print(check_ip("213.120.100.1"))

