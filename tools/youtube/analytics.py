from datetime import date, timedelta
from zoneinfo import ZoneInfo
from datetime import datetime
import re

ACTIVITY = "views,engagedViews,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,likes,comments,subscribersGained"
REPORTS = {"day": ACTIVITY, "country": "views,engagedViews,estimatedMinutesWatched",
           "insightTrafficSourceType": "views,engagedViews,estimatedMinutesWatched",
           "elapsedVideoTimeRatio": "audienceWatchRatio"}


def parse(page):
    names = [col["name"] for col in page.get("columnHeaders", [])]
    return [dict(zip(names, row, strict=True)) for row in page.get("rows", [])]


def report(api, cid, days, dimension, video=None, end=None):
    if dimension == "elapsedVideoTimeRatio" and not video:
        raise ValueError("Retention needs one video")
    if video and not re.fullmatch(r"[A-Za-z0-9_-]{11}", video):
        raise ValueError("Invalid video ID")
    today = datetime.now(ZoneInfo("America/Los_Angeles")).date()
    last = date.fromisoformat(end) if end else today - timedelta(days=1)
    if last > today or days not in (1, 3, 7, 28):
        raise ValueError("Invalid reporting window")
    query = dict(ids="channel==" + cid, startDate=str(last - timedelta(days=days-1)), endDate=str(last),
                 dimensions=dimension, metrics=REPORTS[dimension])
    if video:
        query["filters"] = "video==" + video
    result = []
    while True:
        page = api.reports().query(**query, startIndex=len(result)+1, maxResults=200).execute()
        rows = parse(page)
        result.extend(rows)
        if len(rows) < 200:
            break
    return {"query": query, "collected_at": datetime.now().astimezone().isoformat(),
            "availability": "returned" if result else "no_rows", "rows": result}
