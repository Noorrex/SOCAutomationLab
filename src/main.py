from log_parser import read_logs, parse_log

log_file= 'logs/auth.log'
logs = read_logs(log_file)



for log in logs: 
    event = parse_log(log)
    print("Log Entry:", log)
