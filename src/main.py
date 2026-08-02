from log_parser import read_logs, parse_log
from detector import failed_login_attempts

log_file= 'logs/auth.log'
logs = read_logs(log_file)

events = []

for log in logs: 
    event = parse_log(log)
    events.append(event)

failed_attempts = failed_login_attempts(events)

print(failed_attempts)

   

"""
    Print the log entry and  details in a readable format

"""
