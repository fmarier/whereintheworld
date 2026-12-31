from datetime import datetime
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


def generate(trips, show_location=True):
    data = {'owner': 'Traveller', 'trips': trips}
    if show_location:
        data['show_location'] = True
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / 'trips.json'
        path.write_text(json.dumps(data), encoding='utf-8')
        return subprocess.check_output(
            [sys.executable, '-X', 'utf8', 'whereintheworld', str(path)], encoding='utf-8')


def utc(value):
    return int(datetime.fromisoformat(value + '+00:00').timestamp())


class LocationTests(unittest.TestCase):
    def setUp(self):
        sample = json.loads(Path('sampledb.json').read_text(encoding='utf-8'))
        self.trips = sample['trips']
        self.legs = self.trips[0]['legs']

    def test_sample_trip_uses_local_times_at_each_airport(self):
        page = generate(self.trips)
        self.assertIn('data-start="%d" data-end="%d"' %
                      (utc('2017-03-27T16:15'), utc('2017-03-27T18:03')), page)
        self.assertIn('data-start="%d" data-end="%d"' %
                      (utc('2017-03-27T18:03'), utc('2017-03-27T20:00')), page)
        self.assertIn('In Toronto', page)
        self.assertIn('data-start="%d" data-end="%d"' %
                      (utc('2017-03-27T20:00'), utc('2017-03-28T01:01')), page)
        self.assertIn('En route from Toronto to Vancouver', page)

    def test_crossing_the_date_line(self):
        del self.legs[1:]
        self.legs[0].update(origin='AKL', destination='YVR',
                            departure='2017-03-28T20:00', arrival='2017-03-28T13:00')
        self.assertIn('data-start="%d" data-end="%d"' %
                      (utc('2017-03-28T07:00'), utc('2017-03-28T20:00')),
                      generate(self.trips))

    def test_do_not_guess_across_unknown_or_disconnected_stops(self):
        self.legs[1]['origin'] = 'YUL'
        self.assertNotIn('In Toronto', generate(self.trips))
        self.legs[0]['destination'] = 'Unknown'
        page = generate(self.trips)
        self.assertNotIn('En route from Boston', page)
        self.assertIn('En route from Montréal to Vancouver', page)

    def test_no_location_by_default_or_without_legs(self):
        self.assertNotIn('<script>', generate(self.trips, show_location=False))
        self.assertNotIn('<script>', generate([{'name': 'Undated trip'}]))

    def test_ambiguous_or_nonexistent_wall_times_are_skipped(self):
        del self.legs[1:]
        for departure in ('2017-11-05T01:30', '2017-03-12T02:30'):
            with self.subTest(departure=departure):
                self.legs[0].update(departure=departure, arrival=departure[:10] + 'T05:00')
                self.assertNotIn('En route', generate(self.trips))
