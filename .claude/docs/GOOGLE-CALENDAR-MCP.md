# Google Calendar MCP Integration

## Overview

Google Calendar MCP server is now integrated and available to all agents. This allows automated calendar management for social media content scheduling.

## Available Tools

### 1. **list_calendars**
Lists all available calendars in the Google account.

**Usage:**
```
List all my Google calendars
```

### 2. **list_events**
Lists events from a specific calendar within a date range.

**Parameters:**
- `calendar_id` (optional): Calendar ID (defaults to primary)
- `max_results` (optional): Maximum number of events to return (default: 10)
- `time_min` (optional): Start date/time (ISO 8601 format)
- `time_max` (optional): End date/time (ISO 8601 format)

**Usage:**
```
Show me events from February 12 to February 28, 2026
List next 20 events from my calendar
```

### 3. **create_event**
Creates a new calendar event.

**Parameters:**
- `calendar_id` (optional): Calendar ID (defaults to primary)
- `summary`: Event title/summary
- `start_time`: Event start (ISO 8601 format with timezone)
- `end_time`: Event end (ISO 8601 format with timezone)
- `description` (optional): Event description
- `location` (optional): Event location
- `attendees` (optional): List of attendee emails

**Usage:**
```
Create a calendar event titled "LinkedIn Post: Turkish Furniture Quality" on March 5, 2026 at 10:00 AM Turkey time (Europe/Istanbul timezone) for 30 minutes
```

### 4. **update_event**
Updates an existing calendar event.

**Parameters:**
- `calendar_id` (optional): Calendar ID (defaults to primary)
- `event_id`: Event ID to update
- `summary` (optional): New event title
- `start_time` (optional): New start time
- `end_time` (optional): New end time
- `description` (optional): New description
- `location` (optional): New location

**Usage:**
```
Update event <event_id> description to include platform optimization details
```

### 5. **delete_event**
Deletes a calendar event.

**Parameters:**
- `calendar_id` (optional): Calendar ID (defaults to primary)
- `event_id`: Event ID to delete

**Usage:**
```
Delete event <event_id> from my calendar
```

---

## Timezone Configuration

**IMPORTANT:** All calendar operations use **Europe/Istanbul** timezone (GMT+3) for Commervia.

When creating events, always specify timezone explicitly:
```
2026-03-05T10:00:00+03:00  (Turkey time)
```

---

## Integration with Content Strategy

### Monthly Content Calendar Creation

When Strategy Team creates monthly content plan:

1. **Researcher** → Finds trending topics
2. **Strategist** → Creates 8-12 content themes
3. **Team Lead** → Creates Google Calendar events for each theme

**Calendar Event Format:**
```
Title: [Platform] - [Content Theme Title]
Description:
  Theme ID: tema-123
  Platform: LinkedIn
  Target Audience: International Buyers (Europe)
  Pain Point: Trust deficit, supplier verification
  Key Message: Commervia verification process
  Status: Pending

Start Time: [Optimal posting time]
Duration: 30 minutes (buffer for posting)
```

**Example:**
```
Title: LinkedIn - Verified Supplier Spotlight
Description:
  Theme ID: tema-2
  Platform: LinkedIn
  Target Audience: International Buyers (Global)
  Pain Point: Finding reliable suppliers
  Key Message: 3-step verification process
  Status: Pending

Start: 2026-03-05T10:00:00+03:00 (Tuesday 10 AM Turkey time)
End: 2026-03-05T10:30:00+03:00
```

### Event Status Tracking

Use event **description** field to track content production status:

- `Status: Pending` → Content not created yet
- `Status: Draft Created` → Content Writer finished
- `Status: Optimized` → Platform Optimizer finished
- `Status: Review` → Devil's Advocate reviewing
- `Status: Approved` → Ready to publish
- `Status: Published` → Posted on platform

**Updating Status:**
```
Update event <event_id> description to change status from "Pending" to "Draft Created"
```

---

## Best Practices for Agents

### Strategy Team (Calendar Creation)

**DO:**
- Create events 1-2 weeks in advance
- Use optimal posting times per platform (from SKILL.md files)
- Include all metadata in description (theme ID, platform, audience, pain point)
- Set timezone to Europe/Istanbul (+03:00)

**DON'T:**
- Create overlapping events (check existing events first)
- Use vague titles ("Post 1", "Content 2")
- Forget timezone specification

### Content Team (Calendar Updates)

**DO:**
- Update event description with status changes
- Add content ID or file path to description when content is created
- Keep title and timing unchanged (unless explicitly requested)

**DON'T:**
- Delete events (only update status)
- Change timing without team lead approval
- Remove metadata from description

---

## Example Agent Commands

### Researcher: Check existing calendar
```
"List all events from March 1 to March 31, 2026 to see what content is already planned"
```

### Strategist: Create monthly calendar
```
"Create 12 calendar events for March 2026 content strategy:
- Event 1: LinkedIn, March 5, 10 AM Turkey time, 'Zero Commission Success Stories'
- Event 2: X, March 5, 3 PM Turkey time, 'Commission Comparison Stats'
..."
```

### Content Writer: Update status after draft
```
"Find event titled 'LinkedIn - Verified Supplier Spotlight' and update description to change status to 'Draft Created' and add 'Content File: outputs/verified-suppliers-march5.md'"
```

### Devil's Advocate: Mark as reviewed
```
"Update event <event_id> status to 'Approved' after review"
```

---

## Troubleshooting

### "Authentication Required" Error
- First time using calendar? You'll see OAuth consent screen
- Click "Allow" to grant calendar access
- Refresh token saved to `.claude/mcp-servers/google-calendar/token.json`

### "Calendar Not Found"
- Use `list_calendars` to see all available calendars
- Use correct `calendar_id` (usually "primary" for main calendar)

### "Invalid Timezone"
- Always use IANA timezone format: `Europe/Istanbul`
- Include timezone in ISO 8601 format: `2026-03-05T10:00:00+03:00`

---

## Security Notes

- ✅ OAuth credentials (`credentials.json`) stored locally
- ✅ Refresh token (`token.json`) auto-generated on first auth
- ✅ Never commit these files to git (already in .gitignore)
- ✅ MCP server runs locally, no data sent to third parties

---

## Next Steps

Ready to test! Try:

```
"Show me all events in my Google Calendar for the next 7 days"
```

This will trigger OAuth authentication (first time only) and display your calendar events.
