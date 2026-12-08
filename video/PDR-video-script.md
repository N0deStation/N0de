# NodeStations PDR Video Script and Storyboard

**Assignment:** Preliminary Design Review, 2 to 3 minute recorded group presentation
**Due:** Wed Dec 9, 2026, 5:00pm
**Target runtime:** about 2:40
**Team:** Andy Lian, Orion Wang, Jeffrey Ober, Billy Ye
**Advisor:** Dr. Ying Wang

> Submission reminder. Paste this into the Canvas submission comment, not the video:
> "I pledge my honor that I have abided by the Stevens Honor System."

---

## 1. Defense intent

This is the framing every section speaks from. The station design does not change. Only the story and the user do.

> Ships at sea are often out of reach when a patient needs something only a shore hospital has. Helicopters are limited by weather, crews, and availability. NodeStations is a battery swap station that lands a drone, replaces its battery, and sends it back out in minutes. A chain of these stations across the ocean would let a small drone carry urgent medical cargo far past the range of one battery. This semester we are building and testing one station as a proof of concept.

---

## 2. Storyboard

| Time | Section | Visual | On screen text | Audio | Speaker |
|---|---|---|---|---|---|
| 0:00 to 0:08 | Skit, carrier | Aircraft carrier at sea, cut inside to a medical room. Surgeons around a patient. | "USS [Carrier], 400 miles offshore" | Low tense music, monitor beeps | Actors or stock |
| 0:08 to 0:14 | Skit, carrier | Doctor shakes head at a chart. | "Kidney transplant needed. No matching donor aboard." | Music | Actors or stock |
| 0:14 to 0:21 | Skit, rooftop | Hospital rooftop helipad. Doctor holding an organ cooler, looking at the sky. | "Shore hospital. Donor kidney ready." then "Helicopter grounded. Next flight in 6 hours." | Wind, music | Actors or stock |
| 0:21 to 0:25 | Skit, drone | A drone lands on the rooftop. Doctor clips the cooler on. Drone lifts off. | none | Rotor buzz, music lifts | Stock or animation |
| 0:25 to 0:30 | Skit, globe | Camera pulls up and out to a globe. Glowing dots appear across the ocean, linked in a line from coast to carrier. | none | Music hit | Animation |
| 0:30 to 0:34 | Title | NodeStations logo on dark background. | "NodeStations" | Music | none |
| 0:34 to 0:37 | Roster | Team names and advisor. | "Andy Lian, Orion Wang, Jeffrey Ober, Billy Ye. Advisor Dr. Ying Wang. CPE 423, Stevens Institute of Technology" | Music | none |
| 0:37 to 0:39 | Card | Section card. | "Project Scope" | Music drops under voice | none |
| 0:39 to 1:08 | Scope | Drone flying low over open ocean. Near the end a floating station comes into view and the drone starts to descend. | "Vision: a chain of stations at sea" then "This year: one station on land" | Narration | Speaker 1 |
| 1:08 to 1:38 | Detailed design | Drone touches down. Cut to CAD renders: pad, magnets, swap mechanism, battery holder, base, kill switch. Simple callout labels. | Callouts plus targets: "Under 3 min turnaround", "95% seating over 20+ swaps", "Stop within 1 s" | Narration | Speaker 2 |
| 1:38 to 2:08 | Schedule | Drone lifts off with a fresh battery. Timeline graphic slides in over the flight. Carrier appears on the horizon at the end. | Milestone timeline | Narration | Speaker 3 |
| 2:08 to 2:32 | Cost | Drone lands on the carrier deck. A medic takes the cooler and runs inside. Cost table overlay. | Cost table (see section 3.4) | Narration | Speaker 4 |
| 2:32 to 2:40 | End card | Logo over the globe of stations. Footage credits underneath. | "NodeStations. Every station extends the reach." | Music out | none |

Speaker numbers are placeholders. Assign one section to each member.

---

## 3. Narration

About 150 words per minute, so a 30 second section holds about 70 words. Read each one aloud with a timer before recording.

### 3.1 Project Scope (Speaker 1, 0:39 to 1:08)

> NodeStations is a battery swap station for small drones. When a drone lands, the station locks it in place, swaps the empty battery for a charged one, and charges the old pack for the next flight. Our long term vision is a chain of these stations across the ocean. This year we are building one station on land as a proof of concept. Waterproofing, wave motion, flight control, and military approvals are outside our scope.

### 3.2 Detailed Design (Speaker 2, 1:08 to 1:38)

> The drone lands on a pad at least 180 by 180 millimeters, and a camera on a Raspberry Pi tracks where it sits. An STM32 board drives a servo robotic arm built from an open source design, and a pressure sensor confirms the arm is holding the battery. A 24 volt supply feeds every part through its own fuse inside a sealed steel enclosure. A breaker and a current sensor cut power if anything goes wrong.

Parts named here come from the team BOM. The BOM only lists servo arm parts, so this version assumes the arm was chosen over the gantry. If the gantry is still in the running, change the third sentence back to "We are comparing a simple gantry with an existing open source arm."

On screen callouts: Pad 180 x 180 mm, Raspberry Pi 4 + camera (drone tracking), STM32 (motor control), Servo arm, Pressure sensor (grip check), 24 V supply with per part fuses, NEMA 4X steel enclosure, 15 A breaker + current sensor kill switch. Targets row: Under 3 min turnaround, 95% seating over 20+ swaps, stop within 1 s.

### 3.3 Schedule (Speaker 3, 1:38 to 2:08)

> Our schedule runs from September to May. We finished requirements and feasibility in October and are now wrapping up subsystem design and our design review. Ordering parts and assembly run through late February. In the spring we integrate the sensors and bench test the hardware and software together, then run controlled tests by late March and field tests by mid April. We deliver the proof of concept on May 7.

On screen timeline (from Senior Design Milestone 1.6):

| Phase | Dates |
|---|---|
| Requirements and feasibility | Sep 3 to Oct 29, 2026 (done) |
| System architecture and subsystem design | Oct 3 to Dec 15, 2026 |
| Design review and funding search | Oct 1 to Dec 20, 2026 |
| Firmware setup and manual flight tests | Oct 27 to Nov 17, 2026 |
| Hardware ordering and assembly | Oct 17, 2026 to Feb 26, 2027 |
| Sensor integration, bench tests, software integration | Dec 1, 2026 to Mar 15, 2027 |
| Controlled environment tests | through Mar 29, 2027 |
| Field tests | through Apr 17, 2027 |
| Edge case tests and refinement | through May 7, 2027 |
| Proof of concept delivery | May 7, 2027 |

Schedule sheet issues to fix before the video (the sheet disagrees with itself):
- Gantt row "Hardware Ordering & Physical Assembly" ends on Nov 15, 2025, before it starts. Sheet1 says Feb 26, 2027, which is what we used.
- System architecture ends Nov 7, 2026 on the Gantt but Dec 15, 2026 on Sheet1. We used Dec 15.
- Design review ends Dec 20, 2026 on the Gantt but Nov 3, 2026 on Sheet1. We used Dec 20.
- Proof of concept delivery and edge case testing both end May 7, 2027. Post project evaluation runs May 8 to 14.

### 3.4 Cost (Speaker 4, 2:08 to 2:32)

> Our prototype station costs about 780 dollars in parts, mostly for power and safety. With two test drones and tax, the total is about 1,070 dollars. DJI sells its battery swapping dock only with its own drone, for about 25,100 dollars. A station built for the open ocean would cost more, and we will price that after the prototype.

On screen cost table (from BOM, Jeff sheet):

| Item | Cost (USD) |
|---|---|
| Power and safety (24 V supply, breaker, fuses, wiring, enclosure, fasteners) | 487.89 |
| Control and sensing (Raspberry Pi 4, STM32, camera, current and pressure sensors) | 213.77 |
| Robotic arm (servos, cables, Bluetooth, Arduino, school provided filament) | 78.06 |
| **Station subtotal** | **779.72** |
| Two DJI Tello test drones with batteries | 223.70 |
| **Total before tax** | **1,003.42** |
| **Total with tax** | **1,069.90** |
| DJI Dock 4 with drone, for comparison | about 25,100 |

Source for the DJI figure: KrASIA, DJI Dock 4 adds 25 second battery swaps to cut downtime between flights (Oct. 19, 2026). Station figures from the team BOM (BOM (1).xlsx), which matches Value Proposition v5.

---

## 4. Footage and asset checklist

| Shot | Source | Notes |
|---|---|---|
| Carrier at sea, carrier deck, flight deck crew | DVIDS (dvidshub.net) | U.S. military media, generally public domain. Credit "Imagery courtesy of DVIDS" on the end card. |
| Ship medical room or operating room | DVIDS, or Pexels / Pixabay | Search "ship medical", "operating room", "surgeons". |
| Hospital rooftop helipad | Pexels / Pixabay | Search "hospital helipad", "rooftop". A team member holding a small cooler on any rooftop also works. |
| Organ cooler | Any small cooler with a red "Human Organ for Transplant" label printed and taped on | Cheap prop if acting the rooftop shot. |
| Drone takeoff and flight over water | Pexels / Pixabay | Search "drone over ocean", "drone flying". |
| Globe pull out with stations | Google Earth Studio export, or a stock globe clip | Add glowing dots and a connecting line in the editor. |
| Floating station and carrier landing | Edited composite or simple animation | A still of the station render over ocean footage with a slow zoom is enough. |
| Station closeups | 3D station animation on the project site (n0destation.github.io/N0de) | It is hidden behind an easter egg. Open the site, enter the Konami code (up up down down left right left right B A) or tap the logo five times, then screen record the station. Use a wide browser window and add callout labels in the editor. |
| Title, roster, section cards | Editor text, or slides exported as images | Use the NodeStations logo from `docs/assets/logo.svg`. |
| Schedule timeline, cost table | Slides exported as images | Keep text large, readable in 3 seconds. |

**Editing:** Clipchamp (built into Windows), CapCut, or DaVinci Resolve. Each speaker records narration separately on a phone in a quiet room, then lay the tracks over the footage. Keep background music low under voices.

---

## 5. Graphics

All graphics are 1920x1080 PNGs in [graphics/](graphics/). Files starting with a number are full screen cards. Files starting with `overlay` have a transparent background, so put them on a track above the footage.

| File | Use at | On top of |
|---|---|---|
| `overlay-skit-1-offshore.png` | 0:00 to 0:08 | Carrier footage |
| `overlay-skit-2-no-donor.png` | 0:08 to 0:14 | Medical room footage |
| `overlay-skit-3-hospital.png` | 0:14 to 0:17 | Rooftop footage |
| `overlay-skit-4-grounded.png` | 0:17 to 0:21 | Rooftop footage |
| `01-title.png` | 0:30 to 0:34 | Full screen |
| `02-roster.png` | 0:34 to 0:37 | Full screen |
| `03-section-scope.png` | 0:37 to 0:39 | Full screen |
| `overlay-scope-vision.png` | about 0:50 to 0:56 | Ocean flight footage |
| `overlay-scope-this-year.png` | about 0:56 to 1:04 | Ocean flight footage |
| `04-section-design.png` | quick 1 to 2 s cut at 1:08 | Full screen |
| `overlay-design-panel.png` | 1:10 to 1:38 | Screen recording of the 3D station (keep the station on the left half) |
| `05-section-schedule.png` | quick cut at 1:38 | Full screen |
| `overlay-schedule-timeline.png` | 1:42 to 2:06 | Drone flight footage |
| `06-section-cost.png` | quick cut at 2:08 | Full screen |
| `overlay-cost-table.png` | 2:12 to 2:32 | Carrier landing footage (keep the action on the left half) |
| `07-end-card.png` | 2:32 to 2:40 | Full screen |

The storyboard only gave Scope its own title card. Design, Schedule, and Cost cards are extras, so keep each one to about a second or skip them if time runs short.

To change any wording, edit the text in [graphics/make_graphics.py](graphics/make_graphics.py) and run it again. It needs Chrome or Edge installed.

```powershell
python video/graphics/make_graphics.py
```

Fix the end card credits if you end up not using footage from DVIDS, Pexels, or Pixabay.

---

## 6. Final check before export

- [ ] Roster and project name on screen
- [ ] Scope, detailed design, schedule, and cost all narrated
- [ ] Schedule sheet date conflicts fixed (see 3.3)
- [ ] Arm vs gantry wording confirmed (see 3.2)
- [ ] Runtime between 2:00 and 3:00
- [ ] Footage credits on the end card
- [ ] Honor pledge pasted into the Canvas submission comment
