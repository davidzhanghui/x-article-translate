# How to unslop your UI, part 1

- **Author:** gokhan (@gkurttech)
- **Published:** 2026-12-24T08:22:00.000Z
- **Source:** https://x.com/gkurttech/status/2136014514784989589
- **Format:** Video Tweet (01:03, 1080×1920, instrumental soundtrack with kinetic typography and Before/After UI mockups)

![Cover](./images/cover.jpg)

---

## Original Post Text

How to unslop your UI, part 1

10 things that make an interface look AI-generated, and how to fix each one.

---

## Video Breakdown (01:03)

> Note: The video has no spoken voiceover. It pairs a minimal instrumental track with 10 sequential Before/After UI redesign mockups, followed by a summary screen (`Follow for part 2`).

### #1 — No colored left borders (00:02–00:06)

![Figure 01: #1 No colored left borders — Before vs After](./images/figure-01.jpg)

- **Demo app:** Marlow Bakery (`Orders` / `Menu` / `Customers`) — `Today's orders` (`Add order`)
- **Before (AI slop):** Every order row carries a thick colored left accent stripe (blue, yellow, green, purple, red):
  - `Three tier wedding cake` · `Priya Shah` — `$420` · `2:30 PM`
  - `24 butter croissants` · `Hotel Lindqvist` — `$84` · `3:00 PM`
  - `Lemon birthday cake` · `Tom Baptiste` — `$56` · `3:15 PM`
  - `6 sourdough loaves` · `Corner Table` — `$48` · `4:00 PM`
  - `Dozen pistachio eclairs` · `Ana Ruiz` — `$66` · `4:45 PM`
- **After:** Remove all decorative colored left borders, letting clean neutral surfaces and clear typographic hierarchy carry the list.

### #2 — Delete extra text (00:07–00:11)

![Figure 02: #2 Delete extra text — Before vs After](./images/figure-02.jpg)

- **Demo app:** Fernway — `Export transactions` dialog
- **Before (AI slop):** Five redundant helper sentences clutter the form:
  - Dialog subtitle: *"Exporting lets you take your transactions out of Fernway and save them to a file that you can open in other tools."*
  - Under **Account**: *"Choose the account you would like to export transactions from."* (`Business checking`)
  - Under **Dates**: *"Only transactions inside this range will be included in your file."* (`Jan 1 to Mar 31, 2026`)
  - Under **Format**: *"CSV works best for spreadsheets. PDF works best for printing."* (`CSV` / `PDF`)
  - Below **Export transactions** button: *"Clicking this button will start your export. Your file will download automatically when it is ready."*
- **After:** Delete all redundant explanatory copy; keep only concise field labels, controls, and the primary action button.

### #3 — Never nest modals (00:12–00:17)

![Figure 03: #3 Never nest modals — Before vs After](./images/figure-03.jpg)

- **Demo app:** Calendar (`March 2026`, `New event`)
- **Before (AI slop):** A multi-layer stacked modal flow: `New event` → `Add guests` (`Search people`, `Maya Lindt`, `Jonas Weber`, `Lena Ortiz`, `Create group` / `Add guests`) → `Create group` (`Group name`) → `Discard this group?` (*"Offsite crew won't be saved."*, `Keep editing` / `Discard`).
- **After:** Flatten the entire workflow into a single `New event` modal with inline fields: `Title` (`Team offsite`), `Starts` (`Thu, Mar 12 at 9:00 AM`), and `Guests` (inline chip tokens `Maya`, `Jonas` plus an autocomplete dropdown showing `Lena Ortiz` and `Leo Tan`), with `Cancel` / `Create event`.

### #4 — Write plain copy (00:18–00:22)

![Figure 04: #4 Write plain copy — Before vs After](./images/figure-04.jpg)

- **Demo app:** Cove (`Files` / `Shared` / `Account`)
- **Before (AI slop):** Overly playful, ad-like marketing copy in a utility UI:
  - `Your files, finally free` / button `Let's go!`
  - `Room to breathe` (`42 GB of 100 GB used`) — `Add storage`
  - `Sleep well tonight` (`Last backup today at 2:10 AM`) — `Back up now`
  - `Better together, not apart` (`6 folders`) — `Share folder`
  - `Goodbye, clutter!` (`1.2 GB, removed after 30 days`) — `Delete forever`
- **After:** Plain, literal, scannable UI labels:
  - `Files` / button `Upload files`
  - `Storage` (`42 GB of 100 GB used`) — `Add storage`
  - `Backups` (`Last backup today at 2:10 AM`) — `Back up now`
  - `Shared folders` (`6 folders`) — `Share folder`
  - `Deleted files` (`1.2 GB, removed after 30 days`) — `Delete forever`

### #5 — Critique it, then delete more (00:23–00:28)

![Figure 05: #5 Critique it, then delete more — Before vs After](./images/figure-05.jpg)

- **Demo app:** `Bookings` (`Add booking`)
- **Before (AI slop):** Greeting line (*"Welcome back, Sam. Here is what is happening today."*), 3 KPI cards (`128 Bookings`, `94% Occupancy`, `4.8 Rating`), filter pill tabs (`All` / `Upcoming` / `Past` / `Canceled`), and repetitive booking-source subtext (*"Booked 3 days ago on the website"*, etc.) on every row:
  - `Ines Carvalho` · `Lake cabin` — `Jan 8 to Jan 12`
  - `Marcus Hale` · `Pine cabin` — `Jan 9 to Jan 11`
  - `Yuki Tanabe` · `Ridge cabin` — `Jan 14 to Jan 18`
  - `Dana and Lou` · `Lake cabin` — `Jan 15 to Jan 20`
- **After:** Remove the greeting, KPI strip, unnecessary filter tabs, and noisy metadata sublines so only the core booking list and `Add booking` button remain.

### #6 — Badges are for exceptions (00:29–00:33)

![Figure 06: #6 Badges are for exceptions — Before vs After](./images/figure-06.jpg)

- **Demo app:** Northpier Freight (`Shipments` / `Carriers`) — `Shipments` (`Add shipment`)
- **Before (AI slop):** Colored status badges on every row:
  - `Rotterdam to Oslo` (`Delivered Dec 18`) — green `Delivered` badge
  - `Porto to Dublin` (`Arrives Dec 23`) — blue `On time` badge
  - `Hamburg to Gdansk` (`Arrives Dec 24`) — blue `On time` badge
  - `Antwerp to Bergen` (`Arrives Dec 29, was Dec 24`) — red `Delayed` badge
  - `Malmo to Tallinn` (`Arrives Dec 27`) — blue `On time` badge
  - `Lisbon to Cork` (`Delivered Dec 17`) — green `Delivered` badge
- **After:** Strip badges from normal rows (`Delivered` / `On time`). Show only the single exception — the red `Delayed` badge on `Antwerp to Bergen` — so urgent issues pop immediately.

### #7 — No layout shift (00:34–00:39)

![Figure 07: #7 No layout shift — Before vs After](./images/figure-07.jpg)

- **Demo app:** Casa Marea (`Rooms` / `Restaurant`) — `Double room, sea view` (`$148 per night`, `Feb 6, 2026` / `Feb 9, 2026`, `Book room`, `Free cancellation until Feb 4`)
- **Before (AI slop):** Text, date pickers, and the `Book room` CTA shift downward when the hero image expands after loading (highlighted with a dashed outline and downward arrow).
- **After:** Reserve the exact image container height up front so the image loads in place and zero elements jump down the page.

### #8 — Make the full row clickable (00:40–00:44)

![Figure 08: #8 Make the full row clickable — Before vs After](./images/figure-08.jpg)

- **Demo app:** Linden Clinic (`Patients` / `Calendar`) — `Patients` (`Add patient`)
- **Rows:** `Amara Osei` (`Next visit Jan 6`), `Felix Brandt` (`Next visit Jan 7`), `Rosa Delgado` (`Next visit Jan 7`), `Theo Marsh` (`Next visit Jan 12`), `Wen Li` (`Next visit Jan 15`).
- **Before (AI slop):** Only a tiny underlined `View` link on the far right of each row is clickable.
- **After:** Make the entire row a single generous click target with hover highlight (shown on `Felix Brandt`) and a subtle right chevron `>`.

### #9 — Study real apps (00:45–00:50)

![Figure 09: #9 Study real apps — Wireframe comparison vs Checkout UI](./images/figure-09.jpg)

- **Demo app:** Petal Post (`Shop` / `Cart`) — `Checkout` (`Deliver to: 18 Alder Street, Leeds`, `Delivery date: Sat, Feb 14`, `Card: Visa ending in 4417`, `Total $64.00`, `Place order`).
- **Visual demonstration:** Compares three real-world mobile checkout wireframes side by side, highlighting their shared anchored bottom summary & primary CTA pattern, then applies that proven layout to `Checkout`.

### #10 — Use one skeleton (00:51–00:56)

![Figure 10: #10 Use one skeleton — 4-stage loading sequence](./images/figure-10.jpg)

- **Demo app:** Brightwell Tutoring (`Lessons` / `Messages`) — `Messages`
- **Before (AI slop, progress segments 1–3):** Loading flickers through three mismatched states — a 2×2 card grid skeleton, then an erroneous `"No messages yet"` empty state flash, then a generic text-lines skeleton — before abruptly revealing the real list.
- **After (segment 4 & core takeaway):** Replace the jarring multi-state flashes with a single skeleton that matches the actual message list layout, transitioning cleanly into the loaded inbox (`Hana Brooks`, `Owen Diaz`, `Priya Nair`, `Leo Kowalski`, `Sofia Almeida`).

### Outro Summary (00:57–01:02)

1. No colored left borders
2. Delete extra text
3. Never nest modals
4. Write plain copy
5. Critique it, then delete more
6. Badges are for exceptions
7. No layout shift
8. Make the full row clickable
9. Study real apps
10. Use one skeleton

*Follow for part 2 — @gkurttech*
