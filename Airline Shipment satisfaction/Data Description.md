
# Data Description — `train.csv` (`playground-series-s6e10`)

## Overview
- **Rows:** 699,635
- **Columns:** 23
- **Missing Values:** Only `Arrival Delay in Minutes` has missing values (292 rows).

---

## Columns

### 1. Identifier & Target
- **`id`** (`int64`): Unique row identifier (`0`–`699634`).
- **`satisfaction`** (`bool`): Passenger satisfaction label — `False` (~55.64%) or `True` (~44.36%).

### 2. Numeric Features
- **`Age`** (`int64`): Age of the passenger.
- **`Flight Distance`** (`int64`): Distance of the flight.
- **`Departure Delay in Minutes`** (`int64`): Departure delay duration in minutes.
- **`Arrival Delay in Minutes`** (`float64`): Arrival delay duration in minutes (292 missing values).

### 3. Categorical Features
- **`Gender`** (`object`): `Male`, `Female`
- **`Customer Type`** (`object`): `Loyal Customer`, `disloyal Customer`
- **`Type of Travel`** (`object`): `Business travel`, `Personal Travel`
- **`Class`** (`object`): `Business`, `Eco`, `Eco Plus`

### 4. Service & Experience Ratings
All rating columns are integer scores (`0`–`5`, where `0` indicates not applicable/unrated, except `Baggage handling` which ranges `1`–`5`):

| Column | Type | Scale |
| :--- | :---: | :---: |
| `Inflight wifi service` | `int64` | 0–5 |
| `Departure/Arrival time convenient` | `int64` | 0–5 |
| `Ease of Online booking` | `int64` | 0–5 |
| `Gate location` | `int64` | 0–5 |
| `Food and drink` | `int64` | 0–5 |
| `Online boarding` | `int64` | 0–5 |
| `Seat comfort` | `int64` | 0–5 |
| `Inflight entertainment` | `int64` | 0–5 |
| `On-board service` | `int64` | 0–5 |
| `Leg room service` | `int64` | 0–5 |
| `Baggage handling` | `int64` | 1–5 |
| `Checkin service` | `int64` | 0–5 |
| `Cleanliness` | `int64` | 0–5 |
