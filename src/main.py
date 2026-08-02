from log_parser import read_logs

log_file= 'logs/auth.log'
logs = read_logs(log_file)

print("Log Entries:", logs)
