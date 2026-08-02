def read_logs(file_path):

    with open(file_path, 'r') as file:
        logs = file.readlines()

    return logs

"""

Read the log file and returns all of the entries 


"""

def parse_log(log):

    parts = log.split()

    event = {
        "date": parts[0],
        "time": parts[1],
        "level": parts[2],
        "event": parts[3],
        "user": [parts[4].split("=")[1]],
        "ip": [parts[5].split("=")[1]]
    }

    return event

"""

    Parse a single log entry and returns with date, time, level, and event with a dictionary
    
    """