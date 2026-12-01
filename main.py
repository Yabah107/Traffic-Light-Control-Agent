
from environment import TrafficEnvironment
from lookup_table import generate_lookup_table, get_action

# Create the environment
environment = TrafficEnvironment()

# Generate the lookup table
lookup_table = generate_lookup_table()

# Observe and classify traffic
traffic_state = environment.classify_traffic()

# Set the previous traffic phase
previous_phase = "NORTH_SOUTH"

# Retrieve the agent's decision
action = get_action(
    traffic_state,
    previous_phase,
    lookup_table
)

# Display results
print("TRAFFIC STATE:")
print(traffic_state)

print("\nTOTAL LOOKUP TABLE ENTRIES:")
print(len(lookup_table))

print("\nAGENT'S SELECTED ACTION:")
print(action)
