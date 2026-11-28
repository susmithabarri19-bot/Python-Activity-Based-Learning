# Case Study 10 (Q50): Tuple-Based Route Distance Analysis

[← Back to Repository Index](../README.md)

---

## 1. Problem Statement
Store geographical route waypoints as tuples containing waypoint names and 2D coordinates `(name, x, y)`. Use tuple operations and unpacking to iterate through successive waypoints, compute segment distances using the Euclidean distance formula, calculate total and average route distances, and identify both the longest and shortest route segments.

---

## 2. Objectives
- Represent route stops as immutable coordinate tuples and extend routes via tuple concatenation (`+`).
- Unpack `(name, x, y)` coordinate tuples across consecutive segments.
- Compute segment lengths using the Euclidean formula `((x2 - x1)**2 + (y2 - y1)**2) ** 0.5` without external modules.
- Summarize total distance, average segment length, longest segment, and shortest segment.

---

## 3. Assumptions
- Waypoint coordinates `(x_km, y_km)` are Cartesian planar distances measured in kilometers (`km`).
- At least **2** waypoints are required to form a route segment.
- Route order follows the sequential order of waypoints in `full_route`.

---

## 4. Algorithm
1. **Start** and define `base_route` and `return_stop`; concatenate into `full_route = base_route + return_stop`.
2. Validate `len(full_route) >= 2`; if not, print an error and stop.
3. Initialize `total_distance = 0.0`, `longest_dist = -1.0`, `shortest_dist = -1.0`, `longest_seg = ""`, `shortest_seg = ""`.
4. Loop `i` from `0` to `len(full_route) - 2`:
   - Unpack `name1, x1, y1` from `full_route[i]` and `name2, x2, y2` from `full_route[i + 1]`.
   - Compute `dx = x2 - x1`, `dy = y2 - y1`, and `dist = ((dx * dx) + (dy * dy)) ** 0.5`.
   - Add `dist` to `total_distance` and print the segment breakdown row.
   - Update `longest_dist` / `longest_seg` and `shortest_dist` / `shortest_seg` using conditionals.
5. Compute `avg_seg_dist = total_distance / (len(full_route) - 1)` and print the route summary.
6. **Stop**.

---

## 5. Flowchart

```mermaid
flowchart TD
    A["Start"] --> B["Concatenate base_route + return_stop into full_route"]
    B --> C{"len(full_route) >= 2?"}
    C -- No --> D["Print insufficient waypoints error"] --> J
    C -- Yes --> E["Loop i from 0 to len(full_route) - 2"]
    E --> F["Unpack point i & point i+1 coordinates"]
    F --> G["Compute Euclidean dist & add to total_distance"]
    G --> H["Update longest & shortest segment trackers"]
    H --> E
    E -- Done --> I["Compute average segment & print route summary"]
    I --> J["Stop"]
```

---

## 6. Pseudocode

```text
BEGIN
    SET full_route = base_route + return_stop
    IF LENGTH(full_route) < 2 THEN
        PRINT "ERROR: At least 2 waypoints required"
        STOP
    ENDIF

    SET total_distance = 0.0, longest_dist = -1.0, shortest_dist = -1.0

    FOR i = 0 TO LENGTH(full_route) - 2 DO
        UNPACK name1, x1, y1 FROM full_route[i]
        UNPACK name2, x2, y2 FROM full_route[i + 1]
        dx = x2 - x1
        dy = y2 - y1
        dist = ((dx * dx) + (dy * dy)) ** 0.5
        total_distance = total_distance + dist
        PRINT segment i + 1, dist

        IF dist > longest_dist THEN longest_dist = dist; longest_seg = name1 -> name2 ENDIF
        IF shortest_dist < 0 OR dist < shortest_dist THEN shortest_dist = dist; shortest_seg = name1 -> name2 ENDIF
    ENDFOR

    avg_seg_dist = total_distance / (LENGTH(full_route) - 1)
    PRINT total_distance, avg_seg_dist, longest_seg, shortest_seg
END
```

---

## 7. Python Source Code

Source file: [`solution.py`](./solution.py)

```python
# Case Study 10 (Q50): Tuple-Based Route Distance Analysis
# Strictly uses assigned syllabus: variables, data types, operators,
# conditionals, loops, strings, lists, tuples, tuple operations, and unpacking.

print("=" * 74)
print("TUPLE-BASED ROUTE DISTANCE ANALYSIS")
print("=" * 74)

base_route = (
    ("Campus Gate",    0.0,   0.0),
    ("Central Metro",  3.0,   4.0),
    ("Tech Park",      9.0,   12.0),
    ("River Bridge",   14.0,  12.0),
    ("Airport Hub",    26.0,  17.0),
)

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
```

---

## 8. Test Cases

| TC ID | Segment / Metric | Coordinates | Expected Distance / Result | Actual Result | Status |
| :-: | :--- | :--- | :--- | :--- | :---: |
| TC01 | Seg 1: Campus Gate -> Central Metro | `(0,0) -> (3,4)` | `5.00 km` | `5.00 km` | Pass |
| TC02 | Seg 2: Central Metro -> Tech Park | `(3,4) -> (9,12)` | `10.00 km` | `10.00 km` | Pass |
| TC03 | Seg 3: Tech Park -> River Bridge | `(9,12) -> (14,12)` | `5.00 km` | `5.00 km` | Pass |
| TC04 | Seg 4: River Bridge -> Airport Hub | `(14,12) -> (26,17)` | `13.00 km` (Longest) | `13.00 km` (Longest) | Pass |
| TC05 | Seg 5: Airport Hub -> Depot Yard | `(26,17) -> (26,5)` | `12.00 km` | `12.00 km` | Pass |
| TC06 | Route Totals | All 5 segments | Total `45.00 km`, Avg `9.00 km` | Total `45.00 km`, Avg `9.00 km` | Pass |

---

## 9. Output Screenshots

![Tuple-Based Route Distance Analysis Output](./output.png)

---

## 10. Conclusion
The Tuple-Based Route Distance Analyzer demonstrates how tuples, tuple concatenation, and tuple unpacking cleanly model sequential spatial coordinates and compute accurate route metrics using only core arithmetic operators.
