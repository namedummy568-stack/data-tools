
def calculate_average_species_count(data):
    """
    Calculates the average species count per location from marine data.

    Args:
        data (list of dict): A list of dictionaries, where each dictionary
                             represents a marine observation with keys like
                             'species', 'count', and 'location'.

    Returns:
        dict: A dictionary where keys are locations and values are the
              average species count for that location.
    """
    location_counts = {}
    location_sums = {}

    for observation in data:
        location = observation['location']
        count = observation['count']

        if location not in location_counts:
            location_counts[location] = 0
            location_sums[location] = 0

        location_counts[location] += 1
        location_sums[location] += count

    average_counts = {
        location: location_sums[location] / location_counts[location]
        for location in location_sums
    }
    return average_counts

if __name__ == "__main__":
    sample_data = [
        {'species': 'Blue Whale', 'count': 3, 'location': 'Pacific Ocean'},
        {'species': 'Dolphin', 'count': 12, 'location': 'Atlantic Coast'},
        {'species': 'Blue Whale', 'count': 5, 'location': 'Pacific Ocean'},
        {'species': 'Shark', 'count': 1, 'location': 'Indian Ocean'},
        {'species': 'Dolphin', 'count': 8, 'location': 'Atlantic Coast'},
    ]

    averages = calculate_average_species_count(sample_data)
    print("Average species count per location:")
    for location, avg_count in averages.items():
        print(f"- {location}: {avg_count:.2f}")
