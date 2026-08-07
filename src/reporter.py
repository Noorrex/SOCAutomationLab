import json 

def save_alert(alert):

    try:
        with open("reports/alerts.json", "r") as file:
            alerts = json.load(file)

    except FileNotFoundError:
        alerts = []

    alerts.append(alert)

    with open("reports/alerts.json", "w") as file:
        json.dump(alerts, file, indent=4)
       