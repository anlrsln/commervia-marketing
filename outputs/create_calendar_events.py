#!/usr/bin/env python3
"""
Commervia March 2026 Content Calendar - Google Calendar Bulk Event Creator

Parses the strategy document and creates all 76 events in Google Calendar.
Uses the same OAuth2 credentials as the MCP server.

Usage:
    cd /Users/aarslan/commervia/commervia-claude/.claude/mcp-servers/google-calendar
    source .venv/bin/activate
    python /Users/aarslan/commervia/commervia-claude/outputs/create_calendar_events.py
"""

import os
import re
import sys
import time

# Set working directory to MCP server dir for credentials
MCP_DIR = "/Users/aarslan/commervia/commervia-claude/.claude/mcp-servers/google-calendar"
os.chdir(MCP_DIR)

from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/calendar"]
STRATEGY_FILE = "/Users/aarslan/commervia/commervia-claude/outputs/march-2026-strategy.md"
TIMEZONE = "Europe/Istanbul"


def get_calendar_service():
    """Authenticate and return Google Calendar service."""
    creds = None
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
            creds = flow.run_local_server(port=0)

        with open("token.json", "w") as token:
            token.write(creds.to_json())

    return build("calendar", "v3", credentials=creds)


def parse_events(filepath):
    """Parse calendar events from the strategy markdown file."""
    with open(filepath, "r") as f:
        content = f.read()

    # Find all event blocks between ``` markers in the Google Calendar section
    # Extract the section starting from "## Google Calendar Event Specifications"
    cal_section_match = re.search(
        r"## Google Calendar Event Specifications\s*(.*?)(?=\n## [^#]|\Z)",
        content,
        re.DOTALL,
    )
    if not cal_section_match:
        print("ERROR: Could not find Google Calendar Event Specifications section")
        sys.exit(1)

    cal_section = cal_section_match.group(1)

    # Find all code blocks
    blocks = re.findall(r"```\s*\n(.*?)\n```", cal_section, re.DOTALL)

    events = []
    for block in blocks:
        event = parse_event_block(block)
        if event:
            events.append(event)

    return events


def parse_event_block(block):
    """Parse a single event block into a dict."""
    lines = block.strip().split("\n")
    event = {}

    # Parse Event Title
    for line in lines:
        if line.startswith("Event Title:"):
            event["title"] = line.replace("Event Title:", "").strip()
        elif line.startswith("Date:"):
            event["date"] = line.replace("Date:", "").strip()
        elif line.startswith("Time:"):
            time_str = line.replace("Time:", "").strip()
            # Extract just HH:MM
            time_match = re.match(r"(\d{2}:\d{2})", time_str)
            if time_match:
                event["time"] = time_match.group(1)
        elif line.startswith("Duration:"):
            dur_str = line.replace("Duration:", "").strip()
            # Extract minutes
            dur_match = re.match(r"(\d+)", dur_str)
            if dur_match:
                event["duration_min"] = int(dur_match.group(1))

    # Parse description block
    desc_lines = []
    in_desc = False
    for line in lines:
        if line.startswith("Description:"):
            in_desc = True
            continue
        if in_desc:
            # Stop if we hit a non-indented line that's a top-level field
            if not line.startswith("  ") and ":" in line and not line.startswith("Event"):
                break
            desc_lines.append(line.strip())

    event["description"] = "\n".join(desc_lines)

    if "title" in event and "date" in event and "time" in event:
        return event
    return None


def create_google_event(service, event, dry_run=False):
    """Create a single Google Calendar event."""
    date = event["date"]
    time_str = event.get("time", "09:00")
    duration = event.get("duration_min", 30)

    # Build ISO datetime strings
    start_dt = f"{date}T{time_str}:00"

    # Calculate end time
    hour, minute = map(int, time_str.split(":"))
    end_minute = minute + duration
    end_hour = hour + end_minute // 60
    end_minute = end_minute % 60
    end_dt = f"{date}T{end_hour:02d}:{end_minute:02d}:00"

    body = {
        "summary": event["title"],
        "description": event.get("description", ""),
        "start": {"dateTime": start_dt, "timeZone": TIMEZONE},
        "end": {"dateTime": end_dt, "timeZone": TIMEZONE},
        "colorId": get_color_id(event["title"]),
    }

    if dry_run:
        print(f"  [DRY RUN] {date} {time_str} - {event['title']}")
        return None

    try:
        created = service.events().insert(calendarId="primary", body=body).execute()
        return created.get("id")
    except Exception as e:
        print(f"  ERROR creating event: {e}")
        return None


def get_color_id(title):
    """Assign color based on platform."""
    title_lower = title.lower()
    if "[linkedin]" in title_lower:
        return "9"   # Blueberry (blue)
    elif "[x/twitter]" in title_lower:
        return "8"   # Graphite (dark gray)
    elif "[instagram]" in title_lower:
        return "6"   # Tangerine (orange)
    elif "[facebook]" in title_lower:
        return "7"   # Peacock (teal)
    elif "[reddit]" in title_lower:
        return "11"  # Tomato (red)
    return "1"  # Lavender (default)


def main():
    print("=" * 60)
    print("Commervia March 2026 - Google Calendar Event Creator")
    print("=" * 60)
    print()

    # Parse events
    print(f"Parsing events from {STRATEGY_FILE}...")
    events = parse_events(STRATEGY_FILE)
    print(f"Found {len(events)} events to create.")
    print()

    if not events:
        print("No events found. Exiting.")
        sys.exit(1)

    # Preview
    print("Event Preview (first 5):")
    print("-" * 40)
    for e in events[:5]:
        print(f"  {e['date']} {e.get('time', '??:??')} - {e['title']}")
    if len(events) > 5:
        print(f"  ... and {len(events) - 5} more events")
    print()

    # Ask for confirmation
    mode = input("Choose mode:\n  [1] Create all events (default)\n  [2] Dry run (preview only)\n  [3] Cancel\n> ").strip()

    if mode == "3":
        print("Cancelled.")
        sys.exit(0)

    dry_run = mode == "2"

    if not dry_run:
        # Authenticate
        print("\nAuthenticating with Google Calendar...")
        service = get_calendar_service()
        print("Authenticated successfully!")
    else:
        service = None
        print("\n--- DRY RUN MODE ---")

    print()
    print(f"Creating {len(events)} events...")
    print("-" * 60)

    created_count = 0
    error_count = 0

    for i, event in enumerate(events, 1):
        prefix = f"[{i}/{len(events)}]"
        event_id = create_google_event(service, event, dry_run=dry_run)

        if dry_run:
            created_count += 1
        elif event_id:
            print(f"  {prefix} Created: {event['date']} - {event['title']}")
            created_count += 1
            # Rate limit: avoid hitting Google API quota
            if i % 10 == 0:
                time.sleep(1)
        else:
            print(f"  {prefix} FAILED: {event['title']}")
            error_count += 1

    print()
    print("=" * 60)
    print(f"COMPLETE: {created_count} events created, {error_count} errors")
    if dry_run:
        print("(Dry run - no events were actually created)")
    print("=" * 60)

    # Platform summary
    platforms = {}
    for e in events:
        title = e.get("title", "")
        for p in ["LinkedIn", "X/Twitter", "Instagram", "Facebook", "Reddit"]:
            if f"[{p}]" in title:
                platforms[p] = platforms.get(p, 0) + 1
                break

    print("\nEvents by platform:")
    for p, count in sorted(platforms.items(), key=lambda x: -x[1]):
        print(f"  {p}: {count}")


if __name__ == "__main__":
    main()
