def create_alert(ip, attempts): 
    alert = {
        "alert_type": "Brute Force Attack",
        "severity": "HIGH",
        "source_ip": ip,
        "failed_attempts": attempts,
        "description": f"Multiple failed login attempts detected from IP address {ip}.",


    }

    return alert 