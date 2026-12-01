
from itertools import product

# Possible traffic levels
TRAFFIC_LEVELS = ["LOW", "MEDIUM", "HIGH"]

# Representative vehicle counts for each traffic level
TRAFFIC_VALUES = {
    "LOW": 0,
    "MEDIUM": 4,
    "HIGH": 7
}

# Possible traffic phases
PHASES = ["NORTH_SOUTH", "EAST_WEST"]


def generate_lookup_table():
    """Generate all possible traffic state-action combinations."""

    lookup_table = {}

    # Generate all 81 traffic combinations
    for state in product(TRAFFIC_LEVELS, repeat=4):

        north, south, east, west = state

        # Estimate traffic demand in each direction
        north_south_total = (
            TRAFFIC_VALUES[north] + TRAFFIC_VALUES[south]
        )

        east_west_total = (
            TRAFFIC_VALUES[east] + TRAFFIC_VALUES[west]
        )

        # Consider both possible previous phases
        for previous_phase in PHASES:

            key = (*state, previous_phase)

            if north_south_total > east_west_total:
                action = "NORTH_SOUTH_GREEN"

            elif east_west_total > north_south_total:
                action = "EAST_WEST_GREEN"

            else:
                # Alternate when both sides have equal demand
                if previous_phase == "NORTH_SOUTH":
                    action = "EAST_WEST_GREEN"
                else:
                    action = "NORTH_SOUTH_GREEN"

            lookup_table[key] = action

    return lookup_table


def get_action(traffic_state, previous_phase, lookup_table):
    """Retrieve the appropriate action from the lookup table."""

    key = (
        traffic_state["North"],
        traffic_state["South"],
        traffic_state["East"],
        traffic_state["West"],
        previous_phase
    )

    return lookup_table.get(key, "NORTH_SOUTH_GREEN")
