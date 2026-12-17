#!/usr/bin/env python3
"""Tests for reschedule.py's day mapping. They use made-up plans and touch no trip file.

    python3 -m unittest discover -s tools/latam -v
"""
import base64, datetime as dt, importlib.util, os, unittest

_spec = importlib.util.spec_from_file_location('reschedule', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'reschedule.py'))
rs = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(rs)

START = dt.date(2027, 1, 12)                      # Day 1
day = lambda n: START + dt.timedelta(days=n - 1)  # trip day → date
Tn = lambda d: (d - START).days + 1


def plan(*stays, start=START):
    """plan(('id', nights), ('id', 'guide', nights), …) → stays with arrival and leaving dates"""
    rows = [dict(id=s[0], guide=s[0] if len(s) == 2 else s[1], nights=s[-1]) for s in stays]
    return rs.compute({'start': start.isoformat(), 'stays': rows})


def days(old, new, guide=None):
    """the old trip day → new trip day mapping, as main() builds it for one file"""
    return rs.day_mapper(rs.mapper(old, new, guide=guide), START, Tn)


OLD = plan(('a', 3), ('b', 2), ('c', 4))          # a Day 1 → 4, b Day 4 → 6, c Day 6 → 10


class WholeTripMoves(unittest.TestCase):
    def test_new_start_date_changes_no_trip_day(self):
        new = plan(('a', 3), ('b', 2), ('c', 4), start=START + dt.timedelta(days=7))
        f = rs.mapper(OLD, new)
        self.assertEqual(f(day(5)), day(5) + dt.timedelta(days=7))
        self.assertEqual(f.end(day(10)), day(10) + dt.timedelta(days=7))

    def test_dates_outside_the_trip_are_left_alone(self):
        f = rs.mapper(OLD, plan(('a', 4), ('b', 2), ('c', 4)))
        self.assertEqual(f(dt.date(2026, 12, 14)), dt.date(2026, 12, 14))    # a check date
        self.assertEqual(f(dt.date(2027, 3, 1)), dt.date(2027, 3, 1))


class StayGrowsOrShrinks(unittest.TestCase):
    def test_range_follows_a_stay_that_grows(self):
        g = days(OLD, plan(('a', 3), ('b', 3), ('c', 4)))                    # b is Day 4 → 7 now
        self.assertEqual(rs.map_days('Day 4 → 6', g), 'Day 4 → 7')
        self.assertEqual(rs.map_days('Days 4–6', g), 'Days 4–7')
        self.assertEqual(rs.map_days('Day 6 → 10', g), 'Day 7 → 11')         # the next stay moves a day later

    def test_range_follows_a_stay_that_starts_earlier_and_grows(self):
        g = days(OLD, plan(('a', 2), ('b', 4), ('c', 3)))                    # b is Day 3 → 7 now
        self.assertEqual(rs.map_days('Day 4 → 6', g), 'Day 3 → 7')
        self.assertEqual(rs.map_days('Day 4', g), 'Day 3')
        self.assertEqual(rs.map_days('Day 5', g), 'Day 4')

    def test_days_inside_a_grown_stay_keep_their_place(self):
        g = days(OLD, plan(('a', 3), ('b', 3), ('c', 4)))
        self.assertEqual([g(4), g(5)], [4, 5])
        self.assertEqual(rs.map_days('Day 4 → 5', g), 'Day 4 → 5')           # a part of the stay: not stretched

    def test_stay_that_shrinks_ends_on_its_new_leaving_day(self):
        g = days(OLD, plan(('a', 3), ('b', 2), ('c', 2)))                    # c is Day 6 → 8 now
        self.assertEqual(rs.map_days('Day 6 → 10', g), 'Day 6 → 8')
        self.assertEqual([g(6), g(7), g(8), g(9)], [6, 7, 7, 7])             # its extra days share the last one
        self.assertEqual(g(10), 8)                                           # the day after the trip follows the end

    def test_rows_that_now_share_a_day_are_reported(self):
        g = days(OLD, plan(('a', 3), ('b', 2), ('c', 2)))
        rows = [(n, g(n)) for n in (6, 7, 8, 9)]
        self.assertEqual(rs.collisions(rows), [(7, [7, 8, 9])])
        self.assertEqual(rs.collisions([(1, 1), (2, 2), (2, 2)]), [])        # the same row twice is no clash


class LeavingDay(unittest.TestCase):
    """In a stop's own guide, the day its stay ends is the day you leave it."""

    def test_stop_inserted_after_a_stay(self):
        new = plan(('a', 3), ('b', 2), ('x', 2), ('c', 4))                   # b still Day 4 → 6, then x, c from Day 8
        self.assertEqual(rs.map_days('Day 6', days(OLD, new, guide='b')), 'Day 6')
        self.assertEqual(rs.map_days('Day 6', days(OLD, new)), 'Day 8')      # itinerary: Day 6 was c's arrival
        self.assertEqual(rs.map_days('Day 6', days(OLD, new, guide='c')), 'Day 8')

    def test_route_reordered(self):
        new = plan(('c', 4), ('b', 2), ('a', 3))                             # c Day 1 → 5, b Day 5 → 7, a Day 7 → 10
        g = days(OLD, new, guide='b')
        self.assertEqual(rs.map_days('Day 4 → 6', g), 'Day 5 → 7')
        self.assertEqual(rs.map_days('| Day 6: bus out', g), '| Day 7: bus out')
        self.assertEqual(rs.map_days('Day 4', days(OLD, new, guide='a')), 'Day 10')   # a's own leaving day

    def test_range_about_the_next_stop_follows_that_stop(self):
        new = plan(('a', 3), ('b', 2), ('x', 2), ('c', 4))
        self.assertEqual(rs.map_days('next: Day 6 → 10', days(OLD, new, guide='b')), 'next: Day 8 → 12')

    def test_day_table_row_of_the_leaving_day(self):
        new = plan(('c', 4), ('b', 2), ('a', 3))
        g = days(OLD, new, guide='b')
        m = rs.DAYROW.match('| **Day 6** | Bus out at 08:00 |')
        self.assertEqual(g(int(m.group('n'))), 7)


class GuideWithTwoStays(unittest.TestCase):
    # Arequipa → Colca (two stays, its own guide) → Arequipa again
    OLD = plan(('p', 2), ('aqp', 'arequipa', 2), ('chivay', 'colca', 1), ('sangalle', 'colca', 1), ('aqp-2', 'arequipa', 2), ('z', 3))
    # p 1→3, aqp 3→5, chivay 5→6, sangalle 6→7, aqp-2 7→9, z 9→12

    def test_both_leaving_days_stay_with_their_stay_when_the_route_flips(self):
        new = plan(('z', 3), ('aqp', 'arequipa', 2), ('chivay', 'colca', 1), ('sangalle', 'colca', 1), ('aqp-2', 'arequipa', 2), ('p', 2))
        g = days(self.OLD, new, guide='arequipa')                            # aqp 4→6, colca 6→8, aqp-2 8→10
        self.assertEqual(rs.map_days('Day 3 → 5', g), 'Day 4 → 6')
        self.assertEqual(rs.map_days('Day 5', g), 'Day 6')                   # leave for the canyon
        self.assertEqual(rs.map_days('Day 7 → 9', g), 'Day 8 → 10')
        self.assertEqual(rs.map_days('Day 9', g), 'Day 10')                  # leave Arequipa for good (z is first now)
        self.assertEqual(rs.map_days('Day 9', days(self.OLD, new)), 'Day 1')  # the plain mapping follows z

    def test_day_between_two_stays_of_one_guide_belongs_to_the_second(self):
        new = plan(('p', 3), ('aqp', 'arequipa', 2), ('chivay', 'colca', 1), ('sangalle', 'colca', 2), ('aqp-2', 'arequipa', 2), ('z', 3))
        g = days(self.OLD, new, guide='colca')                               # chivay 6→7, sangalle 7→9
        self.assertEqual(rs.map_days('Day 6', g), 'Day 7')                   # Chivay → Sangalle day
        self.assertEqual(rs.map_days('Day 7', g), 'Day 9')                   # the canyon's own leaving day
        self.assertEqual(rs.map_days('Day 5 → 7', g), 'Day 6 → 9')

    def test_second_stay_shrinks_only_its_own_days_collide(self):
        new = plan(('p', 2), ('aqp', 'arequipa', 2), ('chivay', 'colca', 1), ('sangalle', 'colca', 1), ('aqp-2', 'arequipa', 1), ('z', 3))
        g = days(self.OLD, new, guide='arequipa')
        self.assertEqual([g(3), g(4), g(5), g(7), g(8), g(9)], [3, 4, 5, 7, 7, 8])

    def test_one_stay_split_in_two_by_a_side_trip(self):
        old = plan(('p', 2), ('aqp', 'arequipa', 5), ('z', 3))               # aqp Day 3 → 8
        new = plan(('p', 2), ('aqp', 'arequipa', 2), ('chivay', 'colca', 2), ('aqp-2', 'arequipa', 3), ('z', 3))
        g = days(old, new, guide='arequipa')                                 # aqp 3→5, colca 5→7, aqp-2 7→10
        self.assertEqual([g(3), g(4), g(5), g(6), g(7)], [3, 4, 7, 8, 9])
        self.assertEqual(g(8), 10)                                           # leaving day: after the second stay
        self.assertEqual(rs.map_days('Day 3 → 8', g), 'Day 3 → 10')

    def test_two_stays_merged_into_one(self):
        old = plan(('p', 2), ('leon', 'leon', 3), ('airport', 'leon', 1), ('z', 2))   # leon 3→6, airport 6→7
        new = plan(('p', 2), ('leon', 'leon', 4), ('z', 2))
        g = days(old, new, guide='leon')
        self.assertEqual([g(3), g(4), g(5), g(6)], [3, 4, 5, 6])             # the airport night is León's 4th night
        self.assertEqual(g(7), 7)

    def test_dropped_stay_goes_to_the_next_arrival(self):
        new = plan(('a', 3), ('c', 4))
        g = days(OLD, new)
        self.assertEqual([g(4), g(5)], [4, 4])
        self.assertEqual(g(6), 4)


class BookingLinks(unittest.TestCase):
    def setUp(self):
        self.new = plan(('a', 3), ('b', 3), ('c', 4))                        # b grows by a night
        self.f = rs.mapper(OLD, self.new, guide='b')

    def test_whole_stay_link_covers_the_added_night(self):
        url = f'https://www.booking.com/hotel/x.html?checkin={day(4)}&checkout={day(6)}&group_adults=1'
        self.assertEqual(rs.map_urls(url, self.f), f'https://www.booking.com/hotel/x.html?checkin={day(4)}&checkout={day(7)}&group_adults=1')

    def test_link_for_part_of_a_stay_keeps_its_length(self):
        url = f'https://example.com/?ci={day(6)}&co={day(8)}'               # first 2 of c's 4 nights
        self.assertEqual(rs.map_urls(url, self.f), f'https://example.com/?ci={day(7)}&co={day(9)}')

    def test_single_date_on_the_leaving_day(self):
        f = rs.mapper(OLD, plan(('c', 4), ('b', 2), ('a', 3)), guide='b')   # reordered: b leaves on Day 7
        self.assertEqual(rs.map_urls(f'https://bus.example/?date={day(6)}', f), f'https://bus.example/?date={day(7)}')

    def test_day_month_year_form(self):
        d, n = day(8), day(9)
        self.assertEqual(rs.map_urls(f'https://p10.example/{d.day:02d}-{d.month:02d}-{d.year}/_/1', self.f),
                         f'https://p10.example/{n.day:02d}-{n.month:02d}-{n.year}/_/1')

    def test_google_flights_tfs(self):
        raw = b'\x1a\x1e\x12\n' + day(8).isoformat().encode() + b'j\x07\x08\x01\x12\x03SCLr\x07\x08\x01\x12\x03CJC'
        url = 'https://www.google.com/travel/flights/search?tfs=' + base64.urlsafe_b64encode(raw).decode().rstrip('=') + '&curr=USD'
        out = rs.map_urls(url, self.f)
        got = out.split('tfs=')[1].split('&')[0]
        self.assertIn(day(9).isoformat().encode(), base64.urlsafe_b64decode(got + '=' * (-len(got) % 4)))

    def test_text_outside_links_is_not_a_date(self):
        self.assertEqual(rs.map_urls('checked 2026-12-14', self.f), 'checked 2026-12-14')


class TextRules(unittest.TestCase):
    def test_activity_days_are_not_trip_days(self):
        g = days(OLD, plan(('a', 4), ('b', 2), ('c', 4)))
        self.assertEqual(rs.map_days('Day 2 of the trek, tour days 1–2', g), 'Day 2 of the trek, tour days 1–2')

    def test_holiday_tags_are_recomputed(self):
        events = [{'date': day(5).isoformat(), 'label': '🎭 Carnaval'}]
        self.assertEqual(rs.day_row(5, ' · 🎭 Carnaval · market day ', ' x |', day(5), events), '| **Day 5** · market day · 🎭 Carnaval | x |')
        self.assertEqual(rs.day_row(6, ' · 🎭 Carnaval ', ' x |', day(6), events), '| **Day 6** | x |')

    def test_day_row_is_read_with_and_without_tags(self):
        events = [{'date': day(5).isoformat(), 'label': '🎭 Carnaval'}]
        for row, want in (('| **Day 5** | Walk |', '| **Day 5** · 🎭 Carnaval | Walk |'),
                          ('| **Day 5** · market day | Walk |', '| **Day 5** · market day · 🎭 Carnaval | Walk |'),
                          ('| **Day 6** | Walk |', '| **Day 6** | Walk |')):
            m = rs.DAYROW.match(row); n = int(m.group('n'))
            self.assertEqual(rs.day_row(n, m.group('tags'), m.group('rest'), day(n), events), want)
        self.assertIsNone(rs.DAYROW.match('| **Day 5 (optional)** | Walk |'))

    def test_event_tags_are_not_added_twice(self):
        events = [{'date': day(5).isoformat(), 'label': '🌴 Palm Sunday: Semana Santa starts'}]
        row = rs.day_row(5, '', ' Buffer |', day(5), events)
        m = rs.DAYROW.match(row)
        self.assertEqual(rs.day_row(5, m.group('tags'), m.group('rest'), day(5), events), row)
        self.assertEqual(rs.day_row(6, m.group('tags'), m.group('rest'), day(6), events), '| **Day 6** | Buffer |')   # moved off the event

    def test_weekday_label_on_a_day_row_follows_the_new_date(self):
        m = rs.DAYROW.match('| **Day 5** (Sat) · market day | Walk |')            # Day 5 = Sat 16 Jan 2027
        self.assertEqual((m.group('n'), m.group('wd'), m.group('tags').strip()), ('5', 'Sat', '· market day'))
        self.assertEqual(rs.day_row(6, m.group('tags'), m.group('rest'), day(6), [], wd=True), '| **Day 6** (Sun) · market day | Walk |')
        self.assertEqual(rs.day_row(5, '', ' Walk |', day(5), [], wd=True), '| **Day 5** (Sat) | Walk |')
        self.assertIsNone(rs.DAYROW.match('| **Day 5** | Walk |').group('wd'))

    def test_lines_to_recheck_after_a_shift(self):
        for line in ('closed on Mondays', 'Day 13 (Monday): museums shut', 'the feria runs Thursdays', 'no bus Sat'):
            self.assertTrue(rs.WEEKDAY_SENSITIVE.search(line), line)
        self.assertTrue(rs.EVENT.search('Carnaval (Days 26–29)') and rs.DAYTOK.search('Carnaval (Days 26–29)'))
        self.assertFalse(rs.WEEKDAY_SENSITIVE.search('Day 13: walk to the mirador'))

    def test_to_relative_turns_trip_dates_into_days(self):
        inwin = lambda d: day(0) <= d <= day(11)
        self.assertEqual(rs.to_rel_text('arrive Tue 12 Jan, leave 15 Jan', Tn, inwin), 'arrive Day 1, leave Day 4')
        self.assertEqual(rs.to_rel_text('12 Jan → 15 Jan', Tn, inwin), 'Day 1 → 4')
        self.assertEqual(rs.to_rel_text('opened 12 Jan 2016', Tn, inwin), 'opened 12 Jan 2016')          # history
        self.assertEqual(rs.to_rel_text('checked 14 Dec', Tn, inwin), 'checked 14 Dec')                  # outside the trip
        self.assertEqual(rs.to_rel_text('[x](https://e.com/?d=12 Jan)', Tn, inwin), '[x](https://e.com/?d=12 Jan)')


if __name__ == '__main__':
    unittest.main()
