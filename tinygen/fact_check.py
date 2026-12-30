"""Check generated announcements against the real timetable.

A generated line can sound right and still be impossible: for example, a
07:40 ferry to a ghat that has no 07:40 departure. This module finds those.
"""
import csv
import re


def load_facts(path):
    """Read data/timetable_facts.csv into a list of dicts with lower-case keys:

    {"depart": "07:40", "to": "shimulbari", "jetty": "1", "vessel": "doyel"}
    """
    facts = []
    with open(path, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            facts.append({
                "depart": row["depart"],
                "to": row["to_ghat"].lower().replace(" ghat", ""),
                "jetty": str(row["jetty"]),
                "vessel": row["vessel"].lower().replace("mv ", ""),
            })
    return facts


TIME_RE = re.compile(r"\b(\d{2}:\d{2})\b")
DEST_RES = [re.compile(r"\b(?:to|for) ([a-z]+) ghat\b"), re.compile(r"\b([a-z]+) ghat jaane wali\b")]
JETTY_RE = re.compile(r"\bjetty (\d+)\b")
VESSEL_RE = re.compile(r"\bmv ([a-z]+)\b")


def parse_announcement(text):
    time_match = TIME_RE.search(text)

    destination = None
    for pattern in DEST_RES:
        match = pattern.search(text)
        if match:
            destination = match.group(1)
            break

    jetty_match = JETTY_RE.search(text)
    vessel_match = VESSEL_RE.search(text)

    return {
        "time": time_match.group(1) if time_match else None,
        "to": destination,
        "jetty": jetty_match.group(1) if jetty_match else None,
        "vessel": vessel_match.group(1) if vessel_match else None
    }
    """Pull the claims out of one normalised announcement.

    Return a dict with keys "time", "to", "jetty", "vessel". Use the FIRST
    match of TIME_RE, DEST_RES (try them in order), JETTY_RE and VESSEL_RE.
    A missing value is None. Example:
      "passengers for shimulbari ghat, please board mv doyel at jetty 1. departure at 06:45."
      -> {"time": "06:45", "to": "shimulbari", "jetty": "1", "vessel": "doyel"}
    """
    


def check_announcement(text, facts):
    claims = parse_announcement(text)

    if claims["time"] is None or claims["to"] is None:
        return "no_claim"

    for fact in facts:
        if (fact["depart"] == claims["time"] and
            fact["to"] == claims["to"]):

            if claims["jetty"] is not None:
                if fact["jetty"] != claims["jetty"]:
                    continue

            if claims["vessel"] is not None:
                if fact["vessel"] != claims["vessel"]:
                    continue

            return "valid"

    return "impossible"
