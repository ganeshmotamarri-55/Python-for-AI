# Inputs: change these for each test
model_name = "Demo Model"
request_count = 50
cost_per_request = 0.5
service_active = True
additional_requests = 30

# Calculations
initial_cost = request_count * cost_per_request
updated_requests = request_count + additional_requests
updated_cost = updated_requests * cost_per_request
cost_difference = updated_cost - initial_cost

# Report
print("Model name:", model_name)
print("Service active:", service_active)
print("Initial cost:", initial_cost)
print("Updated requests:", updated_requests)
print("Updated cost:", updated_cost)
print("Cost difference:", cost_difference)