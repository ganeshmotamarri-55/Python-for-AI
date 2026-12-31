daily_limit = int(input("Daily limit: "))
used_requests = int(input("Used requests: "))
new_requests = int(input("New requests: "))
service_active = input("Service active (True/False): ").lower() == "true"
blocked = input("Blocked (True/False): ").lower() == "true"

remaining = daily_limit - used_requests
valid_check = daily_limit >= 0 and used_requests >= 0 and new_requests >= 0
allowed = service_active and not blocked and remaining >= new_requests and valid_check

print("Allowed:", allowed)