# Shaping — Example

Synthetic example; all names, numbers, dates, and claims are placeholders.

**Input:** "Help us shape a way to let customers reschedule appointments. We're not sure whether to build it in-app or use reminder links."

**Output:**

## Boundaries

- **Goal:** customers can move an appointment without contacting support.
- **Non-goals:** recurring bookings, waitlists, and staff-side scheduling rules.
- **Constraints:** existing calendar integration; no new external vendors.
- **Success signal:** fewer reschedule requests reaching support [target to be set].

## Problem

- **Who is affected:** customers with booked appointments and support staff handling changes.
- **Pain:** changing a time requires messaging or calling during business hours.
- **What breaks today:** no self-serve path; changes are manual.
- **Why now:** support volume around scheduling is a repeated complaint [assumption to verify].

### Truths

- The product already stores appointment times and customer contact details.
- The calendar integration supports updating an existing event.
- No policy decision exists yet on minimum notice for changes.

## Solution Shapes

### Shape A: In-app reschedule

- **One-sentence summary:** customers change an appointment from their account page.
- **How it works:** choose a time from available slots, confirm, and update the calendar event.
- **What it costs:** medium complexity; account UI changes; slot availability logic.
- **Where it breaks:** same-day changes, multi-staff availability, no-show policies.
- **Best for:** customers who log in.

### Shape B: Reschedule link in reminder

- **One-sentence summary:** reminders include a link to pick a new time.
- **How it works:** signed link opens a simple time picker; updates the appointment.
- **What it costs:** lower UI complexity; needs secure link handling and expiry.
- **Where it breaks:** forwarded emails, link expiry, customers with no email.
- **Best for:** customers who act from reminders.

## Comparison

| Shape | Risk | Reversibility | Operational complexity | Dependencies | Shippable in slices |
| --- | --- | --- | --- | --- | --- |
| A | Medium | Medium | Medium | Account UI, slots | Yes |
| B | Lower | High | Low | Reminder system, link tokens | Yes |

- **Chosen shape:** B for a first slice — [reason: smaller surface and testable with existing reminders].

## Pitch

- **TL;DR:** add a secure reschedule link to appointment reminders so customers can pick a new time.
- **Appetite:** small batch (pizza size: one topping).
- **Rabbit holes:** cancellation policies, staff calendar edge cases, multi-appointment links.
- **No-gos:** recurring appointments, waitlists, in-app account page.
- **Done when:** a customer can open a reminder link, choose a new available time, and see the calendar updated.

## Open Questions and Next Step

- **Open questions:** minimum notice policy; link expiry length; fallback for customers without email.
- **Next step:** validate the notice policy assumption, then breadboard Shape B.
