def failed_login_attempts(events):

    failed_attempts = {}

    for event in events:

        if event["event"] == "LOGIN_FAILED":

            ip = event["ip"]

            if ip not in failed_attempts:
                failed_attempts[ip] = 1

            else: 
                failed_attempts[ip] += 1 


    return failed_attempts 

"""
            Detects when multiple login attempts have failed 

            Multiple failed login attempts can indicate a potential brute force attack or other suspicious behaaviour 
"""
            

