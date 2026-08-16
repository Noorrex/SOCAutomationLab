def create_alert(ip, attempts,threat_intel): 
    alert = {
        "alert_type": "Brute Force Attack",
        "severity": "HIGH",
        "source_ip": ip,
        "failed_attempts": attempts,
        "description": f"Multiple failed login attempts detected from IP address {ip}.",
        "threat_intelligence": threat_intel


    }

    return alert 