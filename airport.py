import math

def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a))
    return R * c

airports = [
    ("Chennai", 13.0827, 80.2707),
    ("Bangalore", 12.9716, 77.5946),
    ("Hyderabad", 17.3850, 78.4867),
    ("Mumbai", 19.0760, 72.8777),
    ("Delhi", 28.7041, 77.1025)
]

min_distance = float('inf')
closest_pair = None
results = []

for i in range(len(airports)):
    for j in range(i + 1, len(airports)):
        name1, lat1, lon1 = airports[i]
        name2, lat2, lon2 = airports[j]
        dist = haversine(lat1, lon1, lat2, lon2)
        results.append((name1, name2, dist))
        if dist < min_distance:
            min_distance = dist
            closest_pair = (name1, name2)

print("\nAirport List:")
print("{:<12} {:<10} {:<10}".format("Name", "Latitude", "Longitude"))
for name, lat, lon in airports:
    print("{:<12} {:<10} {:<10}".format(name, lat, lon))

print("\nDistances Between Airport Pairs:")
print("{:<12} {:<12} {:<10}".format("Airport 1", "Airport 2", "Distance(km)"))
for r in results:
    print("{:<12} {:<12} {:.2f}".format(r[0], r[1], r[2]))

print("\nClosest Pair:")
print(f"{closest_pair[0]} and {closest_pair[1]}")
print(f"Minimum Distance: {min_distance:.2f} km")
print("\nTime Complexity: O(n^2)")

with open("closest_airports_output.txt", "w") as f:
    f.write("Airport List:\n")
    for name, lat, lon in airports:
        f.write(f"{name}: ({lat}, {lon})\n")

    f.write("\nDistances:\n")
    for r in results:
        f.write(f"{r[0]} - {r[1]}: {r[2]:.2f} km\n")

    f.write("\nClosest Pair:\n")
    f.write(f"{closest_pair[0]} and {closest_pair[1]}\n")
    f.write(f"Minimum Distance: {min_distance:.2f} km\n")

    f.write("\nTime Complexity: O(n^2)\n")

print("\nOutput saved to closest_airports_output.txt")