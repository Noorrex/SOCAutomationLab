def read_logs(file_path):

    with open(file_path, 'r') as file:
        logs = file.readlines()

    return logs

"""

Read the log file and returns all of the entries 


"""