
class TrafficEnvironment:
    def __init__(self):
        # Number of vehicles waiting in each direction
        self.traffic = {
            "North": 5,
            "South": 3,
            "East": 8,
            "West": 2
        }

        # Initial traffic light states
        self.lights = {
            "North": "RED",
            "South": "RED",
            "East": "RED",
            "West": "RED"
        }

        self.current_direction = None

    def get_percept(self):
        """Return the current traffic conditions."""
        return self.traffic.copy()

    def update_traffic_light(self, direction):
        """Change the traffic light for the selected direction."""
        for road in self.lights:
            self.lights[road] = "GREEN" if road == direction else "RED"

        self.current_direction = direction

    def display_environment(self):
        """Display current traffic conditions."""
        print("\n===== TRAFFIC ENVIRONMENT =====")

        for direction in self.traffic:
            print(
                f"{direction}: "
                f"{self.traffic[direction]} vehicles | "
                f"Light: {self.lights[direction]}"
            )


    def classify_traffic(self):
        """Classify traffic levels in each direction."""
        traffic_levels = {}

        for direction, vehicles in self.traffic.items():
            if vehicles <= 2:
                traffic_levels[direction] = "LOW"
            elif vehicles <= 5:
                traffic_levels[direction] = "MEDIUM"
            else:
                traffic_levels[direction] = "HIGH"

        return traffic_levels
