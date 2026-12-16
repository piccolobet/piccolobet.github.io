"""Bulut zamanlayıcısı: GitHub'ın 'schedule' tetiklemesi yoğun saatlerde çalışmaları atlıyor/geciktiriyor.

Bu betik bir GitHub Actions işinde ~5 saat 45 dakika çalışır, İstanbul saatine göre güncelleme saatlerinde
'PiccoloBet günlük' iş akışını kendisi başlatır (workflow_dispatch), süresi dolunca kendini yeniden başlatır.
Aynı anda yalnız bir zamanlayıcı çalışır; saatlik yedek tetikleme zincir koparsa onu yeniden kurar.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Europe/Istanbul")
LIMIT = 345 * 60            # bir zamanlayıcı en fazla bu kadar çalışır (iş sınırı 6 saat)
HEALTHY_AGE = 340           # dk: bundan genç başka zamanlayıcı varsa o sağlıklıdır, bu çıkar
WINDOW = timedelta(minutes=25)
RUN_HOURS = (0, 6, 12, 18)                     # tam çalışma (yeni tahminler)
REFRESH_HOURS = tuple(range(7, 12)) + tuple(range(13, 24)) + (0, 1)  # :30'da yalnız sonuç + sayfa (07:30–01:30)
DAILY = "daily.yml"
SELF = "zamanlayici.yml"


def gh(*args: str) -> str:
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True).stdout


def dispatch(workflow: str, mode: str | None = None) -> None:
    args = ["workflow", "run", workflow] + (["-f", f"mode={mode}"] if mode else [])
    for i in range(3):
        try:
            gh(*args)
            print(f"{datetime.now(TZ):%d.%m %H:%M} başlatıldı: {workflow} {mode or ''}", flush=True)
            return
        except subprocess.CalledProcessError as e:
            print("başlatılamadı, tekrar denenecek:", e.stderr, flush=True)
            time.sleep(30 * (i + 1))


def slots(day: datetime) -> list[tuple[datetime, str]]:
    d = day.replace(hour=0, minute=0, second=0, microsecond=0)
    out = [(d.replace(hour=h), "run") for h in RUN_HOURS]
    out += [(d.replace(hour=h, minute=30), "refresh") for h in REFRESH_HOURS]
    return out


def runs(workflow: str, *extra: str) -> list[dict]:
    return json.loads(gh("run", "list", "--workflow", workflow, "-L", "20", "--json",
                         "databaseId,status,createdAt,updatedAt,conclusion", *extra) or "[]")


def age_min(ts: str) -> float:
    return (datetime.now(timezone.utc) - datetime.fromisoformat(ts.replace("Z", "+00:00"))).total_seconds() / 60


def main() -> None:
    me = os.environ.get("GITHUB_RUN_ID", "")
    others = [r for r in runs(SELF) if r["status"] == "in_progress" and str(r["databaseId"]) != me
              and age_min(r["createdAt"]) < HEALTHY_AGE]
    if others:
        print("Çalışan bir zamanlayıcı zaten var:", others[0]["databaseId"])
        return
    # zincir kopmuşsa kaçırılanı telafi et: son günlük çalışma 90 dk'dan eskiyse hemen tam çalışma
    last = [r for r in runs(DAILY) if r["status"] == "completed"]
    if not last or age_min(last[0]["updatedAt"]) > 90:
        dispatch(DAILY, "run")
    start, fired = time.time(), set()
    while time.time() - start < LIMIT:
        now = datetime.now(TZ)
        for day in (now - timedelta(days=1), now):
            for t, mode in slots(day):
                key = (t.isoformat(), mode)
                if key not in fired and t <= now < t + WINDOW:
                    fired.add(key)
                    dispatch(DAILY, mode)
        time.sleep(60)
    dispatch(SELF)   # süre doldu: yerine yenisini başlat


if __name__ == "__main__":
    sys.exit(main())
