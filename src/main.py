from log_parser import read_logs, parse_log
from detector import failed_login_attempts
from alert import create_alert
from reporter import save_alert
from threat_intel import check_ip 

log_file= 'logs/auth.log'
logs = read_logs(log_file)


events = []

for log in logs: 
    event = parse_log(log)
    events.append(event)

failed_attempts = failed_login_attempts(events)

for ip, attempts in failed_attempts.items():
    if attempts >= 3: 

        threat_intel = check_ip(ip)
        alert = create_alert(ip, attempts, threat_intel)

        save_alert(alert)
        

        

        print("|" * 40), print("SECUITY ALERT"), print("|" * 40)

        print("ALERT TYPE: ", alert["alert_type"])
        print("SEVERITY: ", alert["severity"])
        print("SOURCE IP: ", alert["source_ip"])
        print("FAILED ATTEMPTS: ", alert["failed_attempts"])
        print("DESCRIPTION: ", alert["description"])
        print("THREAT INTELLIGENCE: ", alert["threat_intelligence"])
        print("|" * 40) 

"""
    Print the log entry and  details in a readable format

"""
