# Case Study 10 (Q50): Tuple-Based Route Distance Analysis
# Strictly uses assigned syllabus: variables, data types, operators,
# conditionals, loops, strings, lists, tuples, tuple operations, and unpacking.

print("=" * 74)
print("TUPLE-BASED ROUTE DISTANCE ANALYSIS")
print("=" * 74)

# Geographical waypoints stored as tuples: (waypoint_name, x_km, y_km)
base_route = (
    ("Campus Gate",    0.0,   0.0),
    ("Central Metro",  3.0,   4.0),
    ("Tech Park",      9.0,   12.0),
    ("River Bridge",   14.0,  12.0),
    ("Airport Hub",    26.0,  17.0),
)

# Tuple operation: append final stop using tuple concatenation
return_stop = (("Depot Yard", 26.0, 5.0),)
full_route = base_route + return_stop

if len(full_route) < 2:
    print("ERROR: At least 2 waypoints are required to compute route distances.")
else:
    print(f"Total Waypoints: {len(full_route)}")
    print("\n[SEGMENT-WISE DISTANCE BREAKDOWN]")
    print(f"{'Seg':<5}{'From -> To':<32}{'Start (x,y)':<15}{'End (x,y)':<15}{'Dist (km)'}")
    print("-" * 74)

    total_distance = 0.0
    longest_dist = -1.0
    longest_seg = ""
    shortest_dist = -1.0
    shortest_seg = ""

    for i in range(len(full_route) - 1):
        name1, x1, y1 = full_route[i]
        name2, x2, y2 = full_route[i + 1]

        # Euclidean distance formula: sqrt((x2 - x1)^2 + (y2 - y1)^2)
        dx = x2 - x1
        dy = y2 - y1
        dist = ((dx * dx) + (dy * dy)) ** 0.5
        total_distance = total_distance + dist

        seg_label = name1 + " -> " + name2
        p1_str = "(" + str(x1) + ", " + str(y1) + ")"
        p2_str = "(" + str(x2) + ", " + str(y2) + ")"
        print(f"{i + 1:<5}{seg_label:<32}{p1_str:<15}{p2_str:<15}{dist:.2f}")

        if dist > longest_dist:
            longest_dist = dist
            longest_seg = seg_label

        if shortest_dist < 0 or dist < shortest_dist:
            shortest_dist = dist
            shortest_seg = seg_label

    avg_seg_dist = total_distance / (len(full_route) - 1)

    print("\n[ROUTE SUMMARY]")
    print("-" * 74)
    print(f"Total Segments       : {len(full_route) - 1}")
    print(f"Total Route Distance : {total_distance:.2f} km")
    print(f"Average Segment      : {avg_seg_dist:.2f} km")
    print(f"Longest Segment      : {longest_seg} ({longest_dist:.2f} km)")
    print(f"Shortest Segment     : {shortest_seg} ({shortest_dist:.2f} km)")
    print("=" * 74)
