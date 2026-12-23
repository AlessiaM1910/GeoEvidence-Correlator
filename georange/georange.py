# -*- coding: utf-8 -*-
"""Distances and radius checks between GPS coordinates (Haversine formula)."""

import math

__version__ = "0.1.0"

EARTH_RADIUS_METERS = 6371000.0
METERS_PER_KILOMETER = 1000.0
METERS_PER_MILE = 1609.344  # international mile

try:
    STRING_TYPES = (basestring,)  # Python 2 and Jython
except NameError:
    STRING_TYPES = (str,)


class Coordinate(object):
    """A validated position in decimal degrees."""

    def __init__(self, lat, lon):
        self.lat = _to_finite_float(lat, "Latitude")
        self.lon = _to_finite_float(lon, "Longitude")

        if not (-90.0 <= self.lat <= 90.0):
            raise ValueError("Latitude must be between -90 and 90.")

        if not (-180.0 <= self.lon <= 180.0):
            raise ValueError("Longitude must be between -180 and 180.")

    def as_tuple(self):
        """Return (lat, lon)."""
        return (self.lat, self.lon)

    def distance_to(self, other_point, unit="km"):
        """Return the distance to another coordinate in m, km or mi."""
        _require_coordinate(other_point, "other_point")

        lat1 = math.radians(self.lat)
        lat2 = math.radians(other_point.lat)
        half_lat = (lat2 - lat1) / 2.0
        half_lon = math.radians(other_point.lon - self.lon) / 2.0

        a = (math.sin(half_lat) ** 2
             + math.cos(lat1) * math.cos(lat2) * math.sin(half_lon) ** 2)
        a = min(1.0, max(0.0, a))  # avoid rounding errors
        angle = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))

        return convert_distance(EARTH_RADIUS_METERS * angle, unit)

    def is_within_radius(self, other_point, radius, unit="km"):
        """Return True if the other coordinate is within the radius."""
        radius = _to_finite_float(radius, "Radius")

        if radius < 0:
            raise ValueError("Radius cannot be negative.")

        return self.distance_to(other_point, unit) <= radius


def distance(point_a, point_b, unit="km"):
    """Return the distance between two coordinates."""
    _require_coordinate(point_a, "point_a")
    return point_a.distance_to(point_b, unit)


def within_radius(point_a, point_b, radius, unit="km"):
    """Return True if two coordinates are within the radius."""
    _require_coordinate(point_a, "point_a")
    return point_a.is_within_radius(point_b, radius, unit)


def convert_distance(distance_meters, unit):
    """Convert meters to m, km or mi."""
    distance_meters = _to_finite_float(distance_meters, "Distance")

    if distance_meters < 0:
        raise ValueError("Distance cannot be negative.")

    if not isinstance(unit, STRING_TYPES):
        raise ValueError("Unit must be a string.")

    unit = unit.strip().lower()

    if unit == "m":
        return distance_meters
    if unit == "km":
        return distance_meters / METERS_PER_KILOMETER
    if unit == "mi":
        return distance_meters / METERS_PER_MILE

    raise ValueError("Unsupported unit: {0!r}.".format(unit))


def _require_coordinate(value, name):
    if not isinstance(value, Coordinate):
        raise TypeError("{0} must be a Coordinate instance.".format(name))


def _to_finite_float(value, name):
    try:
        value = float(value)
    except (TypeError, ValueError, OverflowError):
        raise ValueError("{0} must be numeric.".format(name))

    if math.isnan(value) or math.isinf(value):
        raise ValueError("{0} must be finite.".format(name))

    return value
