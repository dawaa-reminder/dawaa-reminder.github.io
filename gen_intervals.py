"""Builds r/<hours>-<phase>.ics: repeating dose alarms for every-N-hours and every-N-days medicines.
phase = 5-minute steps after 2026-12-14 00:00 (local wall time). iPhone only repeats by day,
so e.g. every 10 hours becomes 12 alarms that each repeat every 5 days."""
import os, sys
from datetime import datetime, timedelta
from math import lcm
EPOCH = datetime(2026, 12, 14)
EVERY = [2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 16, 18] + [24 * d for d in range(2, 8)]
TXT = ['💊 وقت الدواء', '🔔 تذكير: وقت الدواء', '⏰ آخر تذكير: وقت الدواء']
out = sys.argv[1] if len(sys.argv) > 1 else 'r'
os.makedirs(out, exist_ok=True)
for n in EVERY:
    cycle = lcm(n, 24)
    for phase in range(n * 12):
        L = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//dawaa-reminder//AR', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH', 'X-WR-CALNAME:تذكير الدواء']
        for k in range(cycle // n):
            for j, off in enumerate((0, 2, 5)):
                s = EPOCH + timedelta(minutes=phase * 5 + off, hours=k * n)
                L += ['BEGIN:VEVENT', f'UID:r{n}-{phase}-{k}-{j}@dawaa-reminder', 'DTSTAMP:20261214T000000Z', f'DTSTART:{s:%Y%m%dT%H%M%S}', 'DURATION:PT5M',
                      f'RRULE:FREQ=DAILY;INTERVAL={cycle // 24}', f'SUMMARY:{TXT[j]}', 'DESCRIPTION:افتح الرابط حتى تشوف صورة دواءك', 'URL:https://dawaa-reminder.github.io/#due',
                      'BEGIN:VALARM', 'ACTION:DISPLAY', f'DESCRIPTION:{TXT[j]}', 'TRIGGER:PT0M', 'END:VALARM', 'END:VEVENT']
        L.append('END:VCALENDAR')
        with open(f'{out}/{n}-{phase}.ics', 'w', encoding='utf-8', newline='') as f:
            f.write('\r\n'.join(L) + '\r\n')
