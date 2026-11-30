# Field Notebook

## What I noticed

This challenge required geospatial OSINT skills to decode six unlabeled lines from a recovered notebook. Each line pointed to a spot in the Philippines using a different coordinate format.

At first, I had to figure out what the random grid numbers, alphanumeric hashes, plus codes, and raw GPS logs meant. I checked the hints and used AI as an assistant to identify the six systems and convert them into standard MGRS military format.

## Validating the locations

Once the coordinates were converted, I plotted and validated every point on the map myself. I also traced Line 2 from its old district back to its current parent city, as hinted by the challenge.

## Solving the final clue

Taking the first letter of each resolved LGU in order spelled out **TINAGO**, pointing to Tinago Falls in Iligan City.

The flag was:

```text
U7{tinago_illigan}
```

## Converted locations

| Format | Converted location | Initial |
| --- | --- | --- |
| MGRS | Tacloban City, Leyte | T |
| Geohash | Iloilo City, Iloilo, via Jaro district | I |
| Maidenhead | Naga City, Camarines Sur | N |
| UTM | Antipolo City, Rizal | A |
| Plus Code | General Santos City, South Cotabato | G |
| NMEA | Olongapo City, Zambales | O |

Together, the initials spell **TINAGO**.
