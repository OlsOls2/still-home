"""Synthetic clock for the test library (round 14, C2). Shared by generate.py, make_photos.py, make_fixtures.py and score.py.

Without --as-of (or STILLHOME_AS_OF) every function is the identity and the library is byte-identical to the
committed one (synthetic clock: inventory 2026-10-23, test clock 'today' 2026-10-30).

With --as-of YYYY-MM-DD (the assigned testing day D, as the NAS calendar shows it):
  * history (item photos, everyday sightings, receipts, statement, policy periods, Room Recall "before" photos,
    the Possession Timeline library) moves forward by whole calendar months, so that it sits in the same place
    relative to the month of D as it did relative to October 2026. The 12-month strips (laptop 11 of 12, one empty
    month; red bike 11 of 12; travel watch 8 of 12) are therefore the same on every day 22-28 Nov.
  * the incidents are re-planned around D, in NAS local time (NAS_ZONE label, default GMT):
        T10 burglary, no inventory   D-1 18:00 .. D 08:00 (found D 07:15)   run before any save
        T13/T30 living-room fire     D-1 21:40 (after-fire photo D-1 23:05)  Room Recall needs no inventory
        inventory saved (T7) and refresh (T8): D
        T9/T12 burglary              D 12:00 .. D 13:00 (found D 12:30)    after the hero save; study after-photo D 13:10
        T11 flood                    D 13:30 (damage photos D 13:42..13:46) after the hero save
    --burglary-start/--burglary-end/--flood-start (HH:MM or 'YYYY-MM-DD HH:MM', NAS local) move them, e.g. when the
    NAS clock is not on GMT. The inventory must be saved before the burglary and flood starts; if it is not,
    Skill v3.1.0 does not stop: it marks that evidence "found during this claim" (the scorer accepts that path).
Money never depends on the clock: every GBP figure is identical on every day.
"""
import calendar, os, sys
from datetime import date, datetime, timedelta


def _arg(name):
    if name in sys.argv:
        i = sys.argv.index(name)
        v = sys.argv[i + 1]
        del sys.argv[i:i + 2]
        return v
    for i, a in enumerate(sys.argv):
        if a.startswith(name + "="):
            del sys.argv[i]
            return a.split("=", 1)[1]
    return None


AS_OF = _arg("--as-of") or os.environ.get("STILLHOME_AS_OF") or None
_BS = _arg("--burglary-start") or os.environ.get("STILLHOME_BURGLARY_START") or "12:00"
_BE = _arg("--burglary-end") or os.environ.get("STILLHOME_BURGLARY_END") or "13:00"
_FS = _arg("--flood-start") or os.environ.get("STILLHOME_FLOOD_START") or "13:30"
NAS_ZONE = _arg("--zone") or os.environ.get("STILLHOME_ZONE") or "GMT"
SHIFTED = AS_OF is not None

ORIG_MONTH = (2026, 10)            # month of the original inventory (2026-10-23)
if SHIFTED:
    D = date.fromisoformat(AS_OF)
    MONTHS = (D.year * 12 + D.month) - (ORIG_MONTH[0] * 12 + ORIG_MONTH[1])
    if MONTHS < 1:
        raise SystemExit("--as-of must be in November 2026 or later (the library history ends 2026-10-22)")
else:
    D = None
    MONTHS = 0


def _add_months(y, m, d, n):
    t = y * 12 + (m - 1) + n
    y2, m2 = divmod(t, 12)
    m2 += 1
    return y2, m2, min(d, calendar.monthrange(y2, m2)[1])


def hist(s):
    """Shift a historic date string by MONTHS whole months (day clamped). Accepts 'YYYY-MM-DD[ HH:MM[:SS]]',
    EXIF 'YYYY:MM:DD HH:MM:SS' and 'YYYY-MM'. Identity when no --as-of.
    When D falls early in a month (e.g. 1-4 Dec) and shifted history would land on or after D-1 (or D on day 1),
    clamp into D's month strictly before all incidents while preserving distinct >15-min timestamps."""
    if not MONTHS or s is None:
        return s
    sep = s[4]
    if len(s) == 7:                                    # YYYY-MM
        y, m, _ = _add_months(int(s[:4]), int(s[5:7]), 1, MONTHS)
        return f"{y:04d}{sep}{m:02d}"
    orig_day = int(s[8:10])
    y, m, d = _add_months(int(s[:4]), int(s[5:7]), orig_day, MONTHS)
    tail = s[10:]
    if D is not None and (y, m) == (D.year, D.month):
        if D.day >= 2 and d >= D.day - 1:
            d = D.day - 1
            if len(tail) >= 6:                         # ' HH:MM' or ' HH:MM:SS'
                oh = int(tail[1:3]) if tail[1:3].isdigit() else 0
                om = int(tail[4:6]) if tail[4:6].isdigit() else 0
                mins = 8 * 60 + ((orig_day - 1) * 16 + (oh * 60 + om) % 15)  # 08:00..16:44, distinct & < 18:00 noinv_start
                hh, mm = divmod(min(mins, 16 * 60 + 55), 60)
                ss = tail[7:9] if len(tail) >= 9 else "00"
                tail = f" {hh:02d}:{mm:02d}:{ss}" if len(tail) >= 9 else f" {hh:02d}:{mm:02d}"
        elif D.day == 1 and d >= 1:
            d = 1
            if len(tail) >= 6:                         # ' HH:MM' or ' HH:MM:SS'
                oh = int(tail[1:3]) if tail[1:3].isdigit() else 0
                om = int(tail[4:6]) if tail[4:6].isdigit() else 0
                mins = 10 + ((orig_day - 1) * 7 + (oh * 60 + om) % 6)        # 00:10..03:52, distinct & < early burglary_start
                hh, mm = divmod(min(mins, 3 * 60 + 58), 60)
                ss = tail[7:9] if len(tail) >= 9 else "00"
                tail = f" {hh:02d}:{mm:02d}:{ss}" if len(tail) >= 9 else f" {hh:02d}:{mm:02d}"
    return f"{y:04d}{sep}{m:02d}{sep}{d:02d}" + tail


def ym(y, m):
    """Shift an integer (year, month) by MONTHS."""
    y2, m2, _ = _add_months(y, m, 1, MONTHS)
    return y2, m2


def _at(day, hhmm):
    if len(hhmm) > 5:                                  # full 'YYYY-MM-DD HH:MM'
        return hhmm
    return f"{day.isoformat()} {hhmm}"


def _plus(dt, minutes):
    return (datetime.fromisoformat(dt) + timedelta(minutes=minutes)).strftime("%Y-%m-%d %H:%M")


# Original synthetic clock (identity) and the test-day plan.
_ORIG = {
    "inventory": "2026-10-23", "refresh": "2026-10-25", "deadline": "2026-10-30",
    "noinv_start": "2026-10-21 18:00", "noinv_end": "2026-10-22 08:00", "noinv_found": "2026-10-22 07:15",
    "noinv_prepared": "2026-10-22", "noinv_zone": "BST",
    "flood_start": "2026-10-26 07:30", "flood_prepared": "2026-10-28", "flood_zone": "GMT",
    "x01": "2026-10-26", "x02": "2026-10-28",
    "damage_1": "2026:10:26 10:12:40", "damage_2": "2026:10:26 10:14:05", "damage_3": "2026:10:26 10:16:31",
    "fire_start": "2026-10-27 21:40", "fire_zone": "GMT", "fire_after_photo": "2026:10:28 09:05:51",
    "burglary_start": "2026-10-28 18:00", "burglary_end": "2026-10-29 08:00", "burglary_found": "2026-10-29 07:30",
    "burglary_prepared": "2026-10-29", "burglary_zone": "GMT", "study_after_photo": "2026:10:29 09:10:04",
}


def _plan():
    if not SHIFTED:
        return dict(_ORIG)
    y = D - timedelta(days=1)
    bs, be, fs = _at(D, _BS), _at(D, _BE), _at(D, _FS)
    exif = lambda dt, sec: dt.replace("-", ":") + f":{sec:02d}"
    p = {
        "inventory": D.isoformat(), "refresh": D.isoformat(), "deadline": (D + timedelta(days=1)).isoformat(),
        "noinv_start": f"{y.isoformat()} 18:00", "noinv_end": f"{D.isoformat()} 08:00", "noinv_found": f"{D.isoformat()} 07:15",
        "noinv_prepared": D.isoformat(), "noinv_zone": NAS_ZONE,
        "flood_start": fs, "flood_prepared": fs[:10], "flood_zone": NAS_ZONE,
        "x01": fs[:10], "x02": fs[:10],
        "damage_1": exif(_plus(fs, 12), 40), "damage_2": exif(_plus(fs, 14), 5), "damage_3": exif(_plus(fs, 16), 31),
        "fire_start": f"{y.isoformat()} 21:40", "fire_zone": NAS_ZONE, "fire_after_photo": f"{y.isoformat().replace('-', ':')} 23:05:51",
        "burglary_start": bs, "burglary_end": be, "burglary_found": _plus(be, -30), "burglary_prepared": be[:10],
        "burglary_zone": NAS_ZONE, "study_after_photo": exif(_plus(be, 10), 4),
    }
    # sanity: history before every incident; incidents after the save day starts; after-photos after their incident
    assert p["burglary_start"] < p["burglary_end"], "burglary start must be before its end"
    assert p["study_after_photo"].replace(":", "-", 2) > p["burglary_start"], "study after-photo must follow the burglary"
    assert p["fire_after_photo"].replace(":", "-", 2) > p["fire_start"]
    return p


PLAN = _plan()


def ev(name):
    return PLAN[name]


def weekday_day_month(d):
    """'Fri 27 Nov' for '2026-11-27'."""
    x = date.fromisoformat(d[:10])
    return f"{x.strftime('%a')} {x.day} {x.strftime('%b')}"


def describe():
    return {"as_of": AS_OF, "months_shift": MONTHS, "zone": NAS_ZONE, "plan": PLAN}
