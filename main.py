
from environment import TrafficEnvironment

environment = TrafficEnvironment()

print("TRAFFIC VEHICLE COUNTS:")
print(environment.get_percept())

print("\nCLASSIFIED TRAFFIC LEVELS:")
print(environment.classify_traffic())
