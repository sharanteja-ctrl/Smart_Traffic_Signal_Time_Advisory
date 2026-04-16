# Smart Traffic Signal Timer Advisor

A Python mini-project that recommends traffic signal timing based on the number of vehicles waiting at an intersection.

## Features

- Classifies traffic density as `Low`, `Medium`, or `High`
- Suggests green signal duration in seconds
- Provides simple driving advice
- Validates input range (`0` to `100`)

## Project Structure

```text
traffic-signal-advisor/
├── README.md
└── traffic_signal_advisor.py
```

## Requirements

- Python 3.8+

## How to Run

```bash
python3 traffic_signal_advisor.py
```

## Sample Run

```text
Enter number of vehicles waiting: 35
Traffic Analysis:
Traffic Density: High
Suggested Green Signal Time: 60 seconds
Advice: Expect delays. Stay patient and avoid honking.
```

## Logic Used

- `0-10` vehicles -> Low density -> `20` seconds
- `11-30` vehicles -> Medium density -> `45` seconds
- `31-100` vehicles -> High density -> `60` seconds
- Outside `0-100` -> invalid input message

## Applications

- City traffic intersections
- Emergency vehicle priority planning
- Smart city prototypes
- School and college zones
- Highway junctions

