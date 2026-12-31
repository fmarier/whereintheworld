# Where in the World

Simple application to share your travel plans with friends, family and colleagues.

## Installation

1. clone the repository
2. write a JSON database file (see `sampledb.json`)

### Usage

1. generate the HTML page: `make index.html`
2. copy the HTML page to the server: `make upload`

### Scheduled location

To show the traveller's scheduled location, add `"show_location": true`
alongside `"owner"` and `"trips"` in your JSON file. This requires Python
3.9 or newer and an IANA time zone database (install `tzdata` if your
system does not provide one).

The browser uses JavaScript to check the schedule each minute. It shows
the route during a journey and the city between connecting legs of the
same trip. It never requests the device's location. Outside these periods,
or if the schedule is ambiguous, no location is shown. Each departure
and arrival uses the local time zone in `airports.json`. Legs with unknown
time zones remain in the itinerary but do not provide a location.

## Copyright notice

Copyright (C) 2013, 2014, 2017-2020, 2022  Francois Marier <francois@fmarier.org>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU Affero General Public License as
published by the Free Software Foundation, either version 3 of the
License, or (at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU Affero General Public License for more details.

You should have received a copy of the GNU Affero General Public License
along with this program.  If not, see <http://www.gnu.org/licenses/>.
