# GeoRange

GeoRange is a small Python library that calculates the distance between two GPS
coordinates and checks whether a point is inside a given radius.

It works with Python 2.7, Python 3 and Jython, and has no dependencies.

## Installation

```
pip install georange
```

## Usage

```python
from georange import Coordinate

rome = Coordinate(41.9028, 12.4964)
milan = Coordinate(45.4642, 9.1900)

rome.distance_to(milan)                  # about 476.9 km
rome.distance_to(milan, "mi")            # about 296.3 miles
rome.is_within_radius(milan, 500, "km")  # True
```

The same checks are available as functions:

```python
from georange import distance, within_radius

distance(rome, milan, "km")
within_radius(rome, milan, 500, "km")
```

## Units

| Unit | Meaning |
| --- | --- |
| `m` | meters |
| `km` | kilometers (default) |
| `mi` | miles |

## Errors

Invalid coordinates, a negative radius or an unknown unit raise `ValueError`.

## Use in Autopsy

Autopsy does not install packages with pip: copy `georange.py` into the folder
of your Python module.

GeoRange was created for
[GeoEvidence-Correlator](https://github.com/AlessiaM1910/GeoEvidence-Correlator),
an Autopsy plugin that finds photos and videos taken inside a search area.

## Accuracy

GeoRange uses the Haversine formula, which treats the Earth as a sphere. The
error is up to about 0.6%, or about 6 meters per kilometer.
