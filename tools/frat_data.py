# Fort Worth UAS Institute FRAT: single source for the web tool (assets/frat-data.js) and the fillable PDF.
# Every item is a yes/no question. "Yes" adds the points shown; "STOP" means a Part 107 conflict (no-go).
# Fields: (question, points or "STOP", [regulation refs], mitigation shown when the answer is Yes)
S = "STOP"
LOW, HIGH = 12, 25  # 0-12 low, 13-24 elevated, 25+ high
SECTIONS = [
 ("pilot", "Pilot and crew", [
  ("Has it been more than 24 calendar months since your knowledge test or FAA recurrent training?", S, ["107.65"], ""),
  ("Do you have a physical or mental condition that would interfere with safe operation?", S, ["107.17"], ""),
  ("Did you get less than 8 hours of rest in the last 24 hours?", 2, [], "Shorten the flight, add a crew member, or reschedule."),
  ("Have you flown this aircraft type fewer than 3 times in the last 30 days?", 2, [], "Fly a short proficiency flight in an open area first."),
  ("Will you fly without a visual observer?", 1, [], "Add a visual observer for complex or busy sites."),
  ("Is the flight complex enough, or the area large enough, to exceed what one pilot can monitor?", 2, [], "Split the job into shorter flights or add crew."),
  ("Is there pressure to complete the flight (deadline, client on site, weather window)?", 3, [], "Agree on stop criteria with the client before launch."),
 ]),
 ("aircraft", "Aircraft and equipment", [
  ("Did the preflight inspection find the aircraft not in a condition for safe operation?", S, ["107.15"], ""),
  ("Did the preflight inspection find a minor discrepancy you assessed as safe?", 2, [], "Document the discrepancy and recheck it after the first flight."),
  ("Are any batteries damaged or swollen, or is there not enough power for the flight plus reserve?", S, ["107.49"], ""),
  ("Are you using older battery packs or planning a tight reserve?", 2, [], "Plan shorter legs and land with a higher reserve."),
  ("Has firmware or app software changed since the last flight, without a test flight?", 3, [], "Test-fly after updates before the mission."),
  ("Has the payload or configuration changed since the last flight, without a test?", 3, [], "Hover-test the new configuration first."),
  ("Will the aircraft fly without Remote ID broadcast, outside an FAA-recognized identification area?", S, ["Part 89"], ""),
 ]),
 ("env", "Weather and environment", [
  ("Is flight visibility under 3 statute miles, or can you not stay 500 feet below and 2,000 feet horizontally from clouds?", S, ["107.51"], ""),
  ("Are winds or gusts above half of the aircraft's wind limit?", 2, [], "Fly lower and stay upwind of the pilot."),
  ("Are winds above 75 percent of the limit, or gusting?", 2, [], "Delay, or land early if gusts build."),
  ("Is precipitation present or nearby?", 2, [], "Delay until it clears unless the aircraft is rated for it."),
  ("Is the temperature near the aircraft or battery limits?", 2, [], "Warm batteries and watch voltage under load."),
  ("Will you fly at night or during civil twilight?", 2, [], "Brief night illusions and add a visual observer."),
  ("Will you fly at night or during civil twilight without anti-collision lighting visible for 3 statute miles?", S, ["107.29"], ""),
  ("Is compass or GPS interference likely (steel structures, towers, power lines)?", 2, [], "Calibrate away from metal and practice manual recovery."),
 ]),
 ("ops", "Operation and site", [
  ("Will you be unable to keep visual line of sight for the whole flight, without a waiver?", S, ["107.31"], ""),
  ("Will the aircraft operate near the limit of visual line of sight?", 3, [], "Reposition the pilot or add a visual observer."),
  ("Will the aircraft fly over non-participating people without a Subpart D category or cover?", S, ["107.39"], ""),
  ("Will people be near the flight area?", 2, [], "Set a perimeter and keep the flight path clear of people."),
  ("Will the flight pass over roads or moving traffic?", 2, [], "Time crossings and avoid lingering over traffic."),
  ("Will you work close to structures, wires, or towers?", 3, [], "Walk the site, mark wires, and set obstacle-avoidance behavior."),
  ("Is this a new site you have not surveyed in person?", 3, [], "Survey the site before launch."),
  ("Are emergency landing areas limited or not yet identified?", 3, [], "Pick alternate landing spots and set return-to-home altitude above obstacles."),
 ]),
 ("decon", "Airspace and deconfliction", [
  ("Is the flight in Class B, C, or D airspace, or a Class E surface area, without ATC authorization?", S, ["107.41"], ""),
  ("Does an active TFR cover the flight area, with no authorization?", S, ["107.47"], ""),
  ("Will you fly without checking NOTAMs and TFRs for this flight?", 5, ["107.49"], "Check NOTAMs and TFRs immediately before launch."),
  ("Is there NOTAM activity or other aviation activity near the flight area?", 2, [], "Note the activity and plan around its times and altitudes."),
  ("Is an airport, heliport, or seaplane base within 5 nautical miles?", 2, [], "Note approach and departure paths."),
  ("Is an airport, heliport, or seaplane base within 2 nautical miles?", 2, [], "Monitor the local frequency and keep altitude low."),
  ("Is low-altitude manned traffic possible (medical, news, police, or utility helicopters; ag aircraft; gliders)?", 2, [], "Plan a descend-and-hold response."),
  ("Is low-altitude manned traffic likely, or is activity known in the area?", 2, [], "Contact the hospital, operator, or airport if practical."),
  ("Is the site inside or near a BVLOS operator's service area?", 3, ["107.37"], "Check the operator's published service area and hours. Plan to descend and hold when its aircraft approach."),
  ("Are other drone crews working nearby (inspection, survey, public safety)?", 1, [], "Coordinate with the other crew before launch."),
  ("Will you fly without an ADS-B In receiver?", 1, [], "Add an ADS-B In receiver."),
  ("Will you fly without monitoring the local frequency?", 1, [], "Carry a handheld radio on the CTAF or tower frequency."),
  ("Will you fly without briefing the crew on scan sectors, call-outs, and the descend-and-hold plan?", 4, ["107.37", "107.49"], "Brief who scans where and what everyone does when traffic is called."),
  ("Will you fly above 200 feet AGL?", 1, [], "Fly as low as the task allows."),
 ]),
]
