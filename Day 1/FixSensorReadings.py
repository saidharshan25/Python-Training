readings = [12, -5, 8, -1, 20]
for i in range(len(readings)):
    if readings[i] < 0:
        readings[i] = 0
print("Updated Sensor Readings:", readings)
