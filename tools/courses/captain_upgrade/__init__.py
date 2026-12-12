"""Captain Upgrade — the Domestic Airlines command course (OM D §2.2).

Built on the company OM D Ed.04 §2.2 (specific training for captains: selection, ground, simulator, line training, line release
check, CRM/TEM verification, progress booklet) and the 20 practical briefings PL 01 to PL 20 of the command upgrade syllabus
(OM D §2.3.6), with the rules taken from OM A (captain duties, fuel, alternates, minima, oxygen, flight time, security),
OM B and SOP Q400 / B737-800 (limits, briefings, non-normal procedures), OM C (minima, aerodrome categories, radio failure,
en-route alternates) and the MEL.

Sources: Domestic Airlines Command Upgrade Handbook (pilot training edition) and Command Upgrade Training Briefing PL 01–PL 20
(company documents — all diagrams in this course come from them). Regulatory basis: ICAO Annex 6 Part I chapter 9,
EASA ORO.FC.205 and AMC1, laws 98-06 and 19-04, executive decree 06-08, executive order 10-140, executive decree 20-343.
Interactive parts: flip cards (definitions, "what would you do?" scenarios) and decision exercises (stop/go, hold/divert...)."""
from courses.perf_common import Q
from courses.crm_tem import cards

_HB = "Domestic Airlines Command Upgrade Handbook"
_PL = "Command Upgrade Training Briefing PL 01–PL 20"


def fig(img, caption, src=_PL):
    return (f'<figure class="lesson-figure"><img src="../media/images/{img}.jpg" alt="{caption}" loading="lazy">'
            f'<figcaption>{caption} <span class="muted">Source: {src}.</span></figcaption></figure>')


def decide(items, labels, hint="Choose the captain's decision for each situation."):
    """Decision exercise (same player behaviour as the TEM sorter). items: (situation, answer key, explanation); labels: {key: label}."""
    out = []
    for text, ans, why in items:
        btns = "".join(f'<button type="button" data-c="{k}">{v}</button>' for k, v in labels.items())
        out.append(f'<div class="tem-item" data-answer="{ans}"><p class="tem-q">{text}</p><div class="tem-btns">{btns}</div>'
                   f'<p class="tem-why" hidden><b>{labels[ans]}</b> — {why}</p></div>')
    return (f'<p class="flip-hint">{hint}</p>'
            f'<div class="tem-sort">{"".join(out)}<p class="tem-score" aria-live="polite"></p></div>')


def scen(items):
    """'What would you do?' flip cards: (title, situation, answer)."""
    return cards(items, hint="What would you do as captain? Think, then tap the card to see the answer.", quiz=True)


LESSONS = [
# 1 ===================================================================== MODULE 1 — THE COMMAND COURSE AND THE CAPTAIN
dict(title="The Command Course (OM D §2.2)", minutes=12,
objectives=["Describe the steps of the command course from selection to release.", "State the entry conditions for each fleet.",
            "Explain how the evaluation, the line training and the line release check are conducted."],
body="""
<h2>Why a command course?</h2>
<p>The command course turns an experienced first officer into a captain: a pilot who holds the leadership, the knowledge and the decision-making capacity to carry the <strong>final legal responsibility</strong> for the flight. Handling skill is assumed; the course develops <strong>command judgement</strong>.</p>
<p>Most pilots who struggle as captain do so because their knowledge of the rules is incomplete or not applied — not because they lack handling skill. You are expected to know where each rule is written, and to apply it.</p>
<p>OM D §2.2 (Specific training for captains) defines the course. It is for company first officers going to their first command on a type they already hold. Officers with command experience on another multi-pilot aircraft follow a shorter version.</p>
""" + fig("course", "The command upgrade course, from selection to the CRM/TEM verification (OM D §2.2).") + """
<h2>Selection</h2>
<table><thead><tr><th>Step</th><th>What happens</th><th>OM D</th></tr></thead><tbody>
<tr><td>Selection file</td><td>After a call for candidates from the Flight Operations Director: request for admission, logbook pages, pilot-in-line theory certificate.</td><td>§2.2.2</td></tr>
<tr><td>Preliminary screening</td><td>Within 10 days after the call closes, the RDFE and the college of instructors list the eligible candidates, ranked by professional seniority.</td><td>§2.2.2.1</td></tr>
<tr><td>Evaluation course</td><td>Ground evaluation (2 h written test, 1 h interview) and a flight evaluation of at least <strong>6 sectors with 3 different TRIs</strong>.</td><td>§2.2.1.3, §2.2.2.2</td></tr>
<tr><td>Final screening</td><td>Flight Operations Director and RDFE decide: both evaluations satisfactory, at least 4 of 5 opinions satisfactory; ranking by merit.</td><td>§2.2.3</td></tr>
</tbody></table>
<h2>Entry conditions (OM D §2.2.1.2, §2.2.2.1)</h2>
<table><thead><tr><th>Condition</th><th>Requirement</th></tr></thead><tbody>
<tr><td>Dash 8-Q200</td><td>2,500 h total, of which 2,000 h on multi-pilot aircraft</td></tr>
<tr><td>Dash 8-Q400</td><td>3,000 h total, of which 2,500 h on multi-pilot aircraft</td></tr>
<tr><td>B737-800</td><td>4,000 h total, of which 3,500 h on multi-pilot aircraft</td></tr>
<tr><td>Age</td><td>Below 56 years at screening</td></tr>
<tr><td>Theory</td><td>Pilot-in-line theory course certificate</td></tr>
<tr><td>Record</td><td>No unsatisfactory check in the last 2 years; no second-degree company or ANAC sanction in the last 2 years; no negative opinion in the last four ECP summary sheets</td></tr>
</tbody></table>
<p>A candidate who fails the evaluation course cannot apply again for two years. A candidate who is not selected keeps the evaluation valid for 12 months. A candidate who fails more than once during the command course can no longer claim a command course (OM D §2.2.3).</p>
<h2>Training phases</h2>
<ul>
<li><strong>Phase 1 — ground:</strong> company policy and the captain's role (one day), systems, normal, abnormal and emergency procedures, mass and balance, MEL/CDL, performance, safety and rescue, CRM/TEM (§2.2.4).</li>
<li><strong>Phase 2 — simulator and aircraft:</strong> left-seat familiarisation; 4 fixed-base sessions of 4 h (one is a check) and 9 full flight simulator sessions of 4 h; a 4 h check by an ANAC-designated TRE; one non-commercial off-line flight and an off-line check (§2.2.4.2, §2.2.4.3).</li>
<li><strong>Phase 3 — line training</strong> under an approved TRI. First command: three phases of at least 15 h / 8 sectors each, ideally with different instructors — <strong>45 h / 24 sectors</strong> in total (§2.2.4.4.1).</li>
</ul>
<h2>Release as captain</h2>
<p>The <strong>line release check (CEL)</strong> is flown over two sectors — one as PF, one as PM — observed by a TRE. It decides the release as captain (§2.2.4.4.2). A <strong>CRM/TEM verification</strong> follows: two sectors with a first officer, observed by a TRI/TRE. It is a verification, not a check: it does not remove the qualification given at the CEL (§2.2.4.4.2.5).</p>
<p>During line training you keep a <strong>progress booklet</strong>: flights, briefings prepared, exercises and approaches flown (OM D §2.2.5). A weak area found early is corrected early.</p>
""" + cards([
    ("RDFE", "Training", "The head of flight crew training: runs the screening with the college of instructors and takes part in the final decision."),
    ("TRI", "Type rating instructor", "Conducts the flight evaluation sectors and the line training; receives and signs the 20 practical briefings."),
    ("TRE", "Type rating examiner", "Conducts the simulator check and the line release check (CEL); designated by the ANAC for the 4 h check."),
    ("CEL", "Line release check", "Two sectors (PF and PM) observed by a TRE. The examiner observes, takes no part in decisions and does not degrade the aircraft state."),
]),
takeaways=["The course develops command judgement; handling is assumed.", "Selection: file, screening, evaluation (6 sectors, 3 TRIs), final screening.",
           "First command line training: 45 h / 24 sectors in three phases.", "The CEL decides the release; the CRM/TEM verification follows."],
check=dict(q="How many sectors are flown at the line release check (CEL)?", options=["One, as PF", "Two: one as PF and one as PM", "Six with three TRIs", "24 sectors"], answer=1,
           explain="Two sectors, one as PF and one as PM, observed by a TRE (OM D §2.2.4.4.2)."),
),
# 2
dict(title="Authority and Responsibility of the Captain", minutes=12,
objectives=["Use the terms command, captain, responsibility and discipline correctly.", "State the captain's authority and duties in OM A §1.4 and §1.5.",
            "Apply the command decision model."],
body="""
<h2>Words with an exact meaning</h2>
""" + cards([
    ("Command", "", "The authority to give orders, and to direct and lead the aircraft and its crew."),
    ("Captain (CDB)", "Pilot in command", "The final authority on the use of the aircraft in company operations (OM A §1.4.1)."),
    ("Responsibility", "", "Accountability. It <b>cannot be delegated</b>: giving a task to the first officer does not remove your responsibility."),
    ("Discipline", "", "Following rules and procedures that exist for a reason — and making sure the crew does too."),
]) + """
<h2>Mission and authority (OM A §1.4)</h2>
<ul>
<li>The captain conducts the aircraft safely and with due regard to passenger comfort, manages the flight and carries out the mission (OM A §1.4.1.1).</li>
<li>The captain is responsible for the safety of everyone and everything on board — from door closure, on the ground, during taxi, take-off, flight and landing (OM A §1.4.2).</li>
<li>The captain may delay or discontinue a flight if the aircraft cannot be operated, may change destination when safety requires it (and reports the reasons), and decides the fuel load within the minimum rules (OM A §1.4.3, SOP §1.11).</li>
<li>The captain must <strong>refuse an ATC clearance</strong> that, in their judgement, affects the safe conduct of the flight (SOP §1.11).</li>
<li>In an emergency, the captain may take any action considered necessary, even against local rules, and then informs the local authorities without delay with the reasons (OM A §1.5.5.3).</li>
<li>The captain reports safety events, passes information to the SMS manager, takes part in safety analyses and reads published safety lessons.</li>
</ul>
<h2>Before and after the flight</h2>
<p>Before the flight the captain confirms that the aircraft is fit for the planned flight and that each crew member holds the required licences and certificates. <strong>Signing</strong> the OFP, fuel request and technical log confirms that the flight can be done safely and within company policy and ANAC regulations (SOP §1.11).</p>
<p>After the flight the captain checks that flight and aircraft reports are complete and, after an incident or accident, prevents erasure of the FDR and CVR (OM A §1.4.1.2).</p>
<h2>Commercial role</h2>
<p>Safety comes first, but the captain also carries commercial responsibility: punctuality, passenger comfort and information, command of the cabin crew and representation of the company (OM A §1.4.4). OM A §1.4.2 asks the captain to keep the timetable <strong>only by means compatible with safety and security</strong>. On the ground, the shift chief (chef de quart) supports the captain during irregularities.</p>
""" + fig("decision", "The command decision model used in all 20 practical briefings.") + """
<h2>The command decision model</h2>
<p>All 20 briefings use the same model. Apply it aloud in the simulator and on the line, and be ready to explain it at the interview and at the line release check: <strong>fly, get safe, gather the facts, list the options, check the rules, decide and brief, act and review, inform</strong>.</p>
<ul><li>Delegating a task never delegates responsibility.</li>
<li>When in doubt, choose the option that keeps the most margins: time, fuel, altitude and runway.</li>
<li>Schedule pressure is real, but the captain has the authority and the duty to delay or cancel when safety requires it.</li></ul>
""" + fig("day", "The captain's day: from report to secured aircraft.") + """
<h2>Your turn</h2>
""" + scen([
    ("ATC clearance", "ATC clears you to descend below the MSA in IMC, with no radar vectors and no approach procedure.", "Refuse the clearance (SOP §1.11). Say <b>unable</b>, state the reason and ask for an alternative. You must refuse any clearance that affects the safe conduct of the flight."),
    ("Local rule", "A medical emergency forces you to land at night at an aerodrome where night landings are not authorised.", "Take the action needed for the safety of the occupants (OM A §1.5.5.3), then inform the local authorities without delay and give the reasons."),
    ("Delay", "Operations ask you to depart on time; the aircraft has an unresolved technical doubt.", "Delay. The timetable is kept only by means compatible with safety (OM A §1.4.2). Decide with maintenance control and inform the CCO."),
]),
takeaways=["The captain is the final authority; responsibility cannot be delegated.", "Refuse an unsafe clearance; in an emergency act, then report.",
           "Your signature means the flight can be done safely and within the rules.", "Fly, get safe, facts, options, rules, decide, act, inform."],
check=dict(q="In an emergency, the captain breaks a local rule to protect the occupants. What must follow?", options=["Nothing", "Inform the local authorities without delay and give the reasons", "Ask the first officer to sign", "Wait for the company to decide"], answer=1,
           explain="OM A §1.5.5.3."),
),
# 3
dict(title="Company Manuals, Documentation and Reports", minutes=11,
objectives=["Find any rule quickly in OM A, OM B, OM C, OM D, SOP, MEL and QRH.", "Check the flight documents before you sign.", "Make the reports that belong to the captain."],
body="""
<h2>Know where each rule is written</h2>
<p>A captain does not need to remember every figure, but must know <strong>where each rule is written</strong> and find it fast, under pressure.</p>
<table><thead><tr><th>Manual</th><th>Where to look</th><th>Why it matters</th></tr></thead><tbody>
<tr><td>OM A (general)</td><td>1 organisation and captain duties, 2 supervision and documents, 4 crew composition, 5 qualification, 6 health, 7 flight time, 8 operating procedures, 9 dangerous goods, 10 security, 11 accidents and incidents, 12 rules of the air, 14 SMS</td><td>Responsibilities, preparation, fuel, alternates, minima, de-icing, oxygen, reporting — the backbone of the course.</td></tr>
<tr><td>OM B (aircraft)</td><td>1 limitations, 4 performance, 5 flight planning, 6 weight and balance, 7 loading, 9 MEL, 10 emergency equipment and oxygen, 11 evacuation</td><td>Limits, performance data, aircraft documents.</td></tr>
<tr><td>SOP</td><td>1 captain responsibility, chain of command, CRM, standard calls, stabilised approach; 2 normal; 3 non-normal; 4 evacuation commands</td><td>How your crew operates every day.</td></tr>
<tr><td>OM C (routes and aerodromes)</td><td>1 minimum altitudes, 2 operating minima, 6 communication failure, 11 aerodrome categories, 12 special limitations, 13 route network</td><td>Which airports you may use, with what minima and what training.</td></tr>
<tr><td>OM D (training)</td><td>2.1 common courses, 2.2 command course, 2.4 recurrent</td><td>What you are taught and how you are checked.</td></tr>
<tr><td>MEL / CDL; QRH</td><td>MEL §II use, §IV procedures, §V repair intervals; QRH non-normal checklists</td><td>Dispatch decisions; immediate actions.</td></tr>
</tbody></table>
<h2>Four families of documents</h2>
<p>Four families of documents: <strong>company</strong> (OM A–D, Safety and Rescue Manual, crew statutes), <strong>official</strong> (Civil Aviation Code, air regulations, AIP), <strong>aircraft</strong> (AFM, MEL, limitation data) and <strong>crew</strong> (Jeppesen charts, checklists, QRH).</p>
<p><strong>Captain's warning:</strong> before every study session and every flight, check that the documents are current. An out-of-date page is a hidden threat.</p>
<h2>The flight documents</h2>
<table><thead><tr><th>Document</th><th>What the captain checks</th></tr></thead><tbody>
<tr><td>Flight file</td><td>OFP, ATC flight plan, TAF/METAR, weight and balance, NOTAMs, take-off and landing card (OM A §2.3.1, §2.6.1, §8.1.10). You sign the OFP at release.</td></tr>
<tr><td>Technical log (ATL / ACL / HIL)</td><td>Every defect recorded and handled per the MEL/CDL; open HIL items mentioned at the take-off briefing (OM A §8.1.9, SOP §2.3).</td></tr>
<tr><td>Load sheet</td><td>Load correct and correctly distributed; last-minute changes within the OM A §8.1.6 tolerance (OM A §1.4.3).</td></tr>
<tr><td>NOTOC</td><td>Dangerous goods or special loads: check before departure and keep on board.</td></tr>
<tr><td>Customs and immigration</td><td>International flights: police, customs and immigration available at the time of use (OM A §8.1.2).</td></tr>
</tbody></table>
<h2>Reports</h2>
<ul>
<li>Post-flight reports: technical report and captain's report — report anything that affected the flight (OM A §2.3.2).</li>
<li>Occurrence reporting through the company system (OM A sections 11 and 14). After an accident or serious incident, report to the Minister of Transport and the operator within the legal delay, and protect the flight recorders.</li>
<li>Births and deaths on board are recorded by the captain (OM A §1.4.2).</li>
<li>Air proximity (Airprox): report by radio at once, then confirm in writing.</li>
<li>Lightning or bird strike: report to ATC and in the technical log; maintenance inspection before the next flight.</li>
</ul>
""" + cards([
    ("HIL", "Hold item list", "The list of deferred defects in the technical log. Brief the open items at the take-off briefing."),
    ("NOTOC", "Notification to captain", "Dangerous goods and special loads: class, UN number, quantity and hold position. Kept on board."),
    ("LMC", "Last-minute change", "A change to passengers or hold load after the load sheet; above the OM A tolerance, a new load sheet is required."),
    ("OFP", "Operational flight plan", "The computerised flight plan: route, levels, fuel, times. Signed by the captain and used for fuel monitoring."),
]),
takeaways=["OM A policy, OM B aircraft, OM C aerodromes, OM D training, SOP daily operation.", "Check revision status before you study and before you fly.",
           "Never sign a figure you have not checked.", "Report: technical, captain, occurrence, Airprox."],
check=dict(q="Which manual contains the aerodrome categories A, B and C?", options=["OM A", "OM B", "OM C", "OM D"], answer=2, explain="OM C §11.1."),
),
# 4
dict(title="Leadership, Communication, Decision Making and TEM", minutes=13,
objectives=["Lead the crew with a balanced authority gradient.", "Apply a structured decision method.", "Manage first officers, cabin crew, ground staff and passengers as captain."],
body="""
<h2>A captain is a leader first</h2>
<p>Good decisions need good information, and good information comes from good communication with the crew, the ground and the passengers.</p>
<ul>
<li>Say what you mean in plain words; use the standard calls of SOP §1.33 and standard phraseology.</li>
<li>Every change to an instrument or setting is announced and acknowledged (SOP §1.32.1).</li>
<li>Listen to your first officer: they are your second opinion and must feel free to challenge you. The PM calls deviations and, if the PF does not respond, takes control (SOP §3.18.1).</li>
<li>French and English are the company working languages (OM A §2.4.4); English is used on the radio.</li>
</ul>
<h2>The authority gradient</h2>
<p>A gradient that is too steep silences the first officer; a gradient that is too flat leaves nobody in charge. Both degrade safety. Ask for opinions before you decide — "What do you think?" — then decide and brief clearly. Asking does not give up your authority.</p>
<h2>Decision making in five steps</h2>
<ol><li><strong>Gather the facts:</strong> what has happened, aircraft state, fuel, weather, time available.</li>
<li><strong>List the options,</strong> including the safest one (holding, diverting, returning).</li>
<li><strong>Check the rules:</strong> limitations, MEL, SOP, OM A.</li>
<li><strong>Decide and brief:</strong> tell the crew what you will do and why.</li>
<li><strong>Act and review:</strong> monitor the result and be ready to change the plan.</li></ol>
<h2>Threat and error management</h2>
<p>OM D §1.5 defines CRM/TEM training; the command course includes 9 h of CRM/TEM. Anticipate threats before they arrive — weather, terrain, traffic, technical status, fatigue, time pressure — brief them and agree what each pilot will do. CRM/TEM is assessed in every simulator session and at the line release check.</p>
<h2>Workload and task sharing</h2>
<ul>
<li>PF flies; PM monitors, runs checklists and communicates (SOP §1.21–1.23). <strong>PIC decides</strong>, whatever the seat.</li>
<li>For a complex failure, consider giving control to the first officer so you can manage the problem: "I have control" / "You have control".</li>
<li>Aviate, navigate, communicate. Defer administrative work to non-critical phases; sterile flight deck below 10,000 ft (SOP §1.32.2).</li>
</ul>
<h2>New situations, new people</h2>
<h2>First officers and two captains</h2>
<ul>
<li><strong>First officers:</strong> respect experience and listen, but remain the captain. A new captain (less than 150 h or 3 months on type) is paired with an experienced first officer (OM A §4.1.3). If a first officer's performance is below standard, tell them; if problems continue, speak to the fleet chief.</li>
<li><strong>Two captains:</strong> agree before the flight who is pilot in command. The left-seat pilot takes control at about 50 kt for a rejected take-off if the PF is in the right seat (SOP §3.1).</li>
</ul>
<h2>Cabin crew, ground and passengers</h2>
<ul>
<li><strong>Cabin crew:</strong> brief before flight — captain identity, delays, flight time, weather, turbulence, MEL items, communications, flight deck entry, passwords (SOP §2.1, §2.2). Receive "Cabin secure" before take-off and landing.</li>
<li><strong>Ground:</strong> CCO and shift chief (flight following, delays), handling agents, maintenance control (MEL decisions), fleet chief and chief pilot.</li>
<li><strong>Passengers:</strong> welcome PA with flight time and weather; in an abnormal event give clear and honest information. For disruptive passengers apply OM A section 10; the captain may refuse carriage and divert.</li>
<li><strong>Handover:</strong> technical status, open HIL items, fuel, weather, passengers, delays and anything unusual (SOP §2.28).</li>
</ul>
<h2>Your turn</h2>
""" + scen([
    ("The senior first officer", "Your first officer has 12 years more experience than you and suggests a different runway.", "Listen and weigh the suggestion on its merits: experience is a resource. Then decide and brief clearly. Respect experience, but remain the captain."),
    ("Silent first officer", "Your first officer has said nothing during a busy approach in bad weather.", "Lower the gradient: ask openly — \"What do you see? Any concern?\" A silent PM is a lost defence."),
    ("Complex failure", "A hydraulic failure needs a long QRH procedure while you are flying a hold in IMC.", "Consider giving control to the first officer: \"You have control.\" You manage the failure, the decision and the communication."),
    ("Disruptive passenger", "Cabin crew report an aggressive passenger who refuses instructions before door closure.", "Apply OM A section 10: involve the ground staff and police. The captain may refuse carriage."),
]),
takeaways=["Lead with a balanced authority gradient: ask, then decide.", "Facts, options, rules, decide and brief, act and review.",
           "PF flies, PM monitors, PIC decides.", "Brief the cabin crew and keep passengers informed honestly."],
check=dict(q="A new captain on the Q400 is rostered with:", options=["Any first officer", "An experienced first officer", "Another new captain", "A TRI only"], answer=1,
           explain="New = less than 150 h or 3 months on type; paired with an experienced first officer (OM A §4.1.3)."),
),
# 5 ===================================================================== MODULE 2 — OPERATIONAL FRAMEWORK
dict(title="PL 08 — Air Traffic Regulations", minutes=11,
objectives=["Distinguish flight rules from meteorological conditions.", "Manage flight plans and ATS.", "Apply radio failure and interception procedures; report correctly."],
body="""
<h2>Flight rules and weather</h2>
<p>IFR or VFR is a <strong>rule</strong>; IMC or VMC is the <strong>weather</strong>. A company IFR flight may be flown in VMC, but a VFR flight may never continue into IMC. IFR is the standard for all commercial flights; VFR is exceptional (ferry, positioning) and only when approved. Minimum IFR altitudes are in OM C section 1.</p>
<h2>Flight plans</h2>
<p>Every company flight is covered by an ATC flight plan, individual or repetitive (RPL). The captain checks that the filed plan matches the OFP — route, level, speed, alternates, equipment codes.</p>
<ul><li>Delay: update the plan when the delay exceeds the AIP tolerance.</li>
<li>Change of aircraft or degraded equipment (RNAV or RVSM capability lost): amend the equipment codes.</li>
<li>IFR plans close automatically on landing at a controlled aerodrome; otherwise the crew closes them.</li></ul>
<h2>Air traffic services</h2>
<table><thead><tr><th>Service</th><th>Captain's use</th></tr></thead><tbody>
<tr><td>Air traffic control</td><td>Clearances and instructions — accept only those that are safe.</td></tr>
<tr><td>Flight information</td><td>Weather, aerodrome status, traffic information.</td></tr>
<tr><td>Alerting</td><td>Triggered by MAYDAY/PAN or by loss of contact.</td></tr>
<tr><td>Radar</td><td>Identification and vectors — remain aware of terrain when vectored.</td></tr>
</tbody></table>
<p><strong>Captain's warning:</strong> a radar vector does not transfer terrain responsibility in every case. Know the minimum safe altitude at all times and question any clearance below it.</p>
""" + fig("radiofail", "Radio communication failure decision (OM C §6.1 and the AIP).") + """
<h2>Radio communication failure</h2>
<p>First try every means: other frequencies, second VHF, relay by another aircraft, company frequency. Then apply OM C §6.1 and the AIP of the State: <strong>squawk 7600</strong>. In VMC, continue in VMC, land at the nearest suitable aerodrome and report arrival by any means. In IMC, keep the last assigned level and speed for the time required, then the flight-planned profile; proceed to the approach fix, hold and start the approach at or close to the expected time.</p>
<h2>Visual signals and interception</h2>
<p>Light signals and interception signals are in ICAO Annex 2 and the Jeppesen emergency pages. If intercepted: follow the interceptor's instructions, try to contact it on 121.5 MHz, squawk 7700 unless instructed otherwise, and inform ATC. A flashing red light from the tower: in flight, aerodrome unsafe, do not land; on the ground, taxi clear of the landing area.</p>
<h2>Reporting</h2>
<p>Report every Airprox by radio at once and confirm in writing. Incidents go through the company reporting system (OM A sections 11 and 14). After an accident or serious incident: report to the authorities and the operator within the legal delay, protect the flight recorders, record the facts.</p>
<h2>Your turn</h2>
""" + decide([
    ("Radio failure confirmed in VMC, 40 NM from destination.", "vmc", "Squawk 7600, continue in VMC, land at the nearest suitable aerodrome and report arrival."),
    ("Radio failure confirmed in IMC in cruise.", "imc", "Squawk 7600, keep last assigned level and speed for the required time, then the flight-planned profile and approach."),
    ("You are vectored below the MSA at night with no explanation.", "question", "Question the clearance: terrain responsibility may remain yours."),
], {"vmc": "VMC procedure", "imc": "IMC procedure", "question": "Question ATC"}),
takeaways=["IFR/VFR is a rule; IMC/VMC is the weather.", "Check the filed flight plan against the OFP.", "Know the radio failure procedure before you need it.", "Airprox: radio at once, then in writing."],
check=dict(q="Squawk code for radio communication failure:", options=["7500", "7600", "7700", "2000"], answer=1, explain="7600."),
),
# 6 ===================================================================== MODULE 3 — FLIGHT PREPARATION
dict(title="PL 02 — Fuel Management", minutes=13,
objectives=["Calculate the minimum block fuel and its components.", "Monitor fuel in flight and detect a leak.", "Use MINIMUM FUEL and MAYDAY FUEL correctly."],
body="""
<h2>The captain decides — never below the minimum</h2>
<p>The aircraft must carry enough usable fuel to complete the flight safely, with reserves for the unexpected (OM A §8.1.5). Too little fuel is dangerous; too much costs money, adds mass and reduces performance margins.</p>
""" + fig("fuel", "Composition of the fuel load (company values in OM A §8.1.5).") + """
<h2>Minimum fuel</h2>
<p><strong>Minimum fuel = taxi + trip + contingency + destination alternate + final reserve</strong>, plus additional fuel when required.</p>
<ul>
<li><strong>Final reserve:</strong> 30 min holding at 1,500 ft above the aerodrome (turbine aircraft). It must remain on landing.</li>
<li><strong>Additional fuel:</strong> when the minimum does not cover an engine or pressurisation failure at the most critical point, or other requirements.</li>
<li><strong>Discretionary fuel:</strong> the captain's decision, never below the minimum (OM A §8.1.5.2.4). In-flight re-clearance is not used by the company.</li>
<li><strong>Isolated aerodrome:</strong> two hours of cruise fuel replace the alternate fuel when no alternate exists (OM A §8.1.2.7).</li>
</ul>
<h2>Critical scenarios</h2>
<table><thead><tr><th>Scenario</th><th>Captain's check</th></tr></thead><tbody>
<tr><td>Engine failure (N-1)</td><td>Lower level, longer time: fuel from the critical point to an en-route alternate.</td></tr>
<tr><td>Depressurisation</td><td>Descent to 10,000 ft or MSA, fuel flow rises sharply: fuel at low level to the nearest suitable aerodrome.</td></tr>
<tr><td>Weather</td><td>Holding, re-routing, approach delays, icing: discretionary fuel and choice of alternates.</td></tr>
</tbody></table>
<h2>Extra fuel and the transport coefficient</h2>
<p>Express extra fuel in <strong>minutes</strong>, not kilograms: "10 minutes of holding" is easy to brief and to compare with delay information. Fuel carried but not needed burns part of itself: tankering is worth it only when the price difference is larger than the extra burn (OFP or tankering tables).</p>
""" + fig("fueldecision", "In-flight fuel decision process (OM A §8.3.7).") + """
<h2>In-flight monitoring</h2>
<p>Check fuel at every waypoint and at least every 30 minutes, record it on the OFP and compare with the plan (SOP §1.20). Check <strong>fuel used + fuel on board</strong> against the departure figure to detect a leak. If the estimated fuel at destination falls below alternate fuel plus final reserve, assess the traffic and conditions and decide to continue or divert so as to land with at least final reserve; ask ATC for delay information (OM A §8.3.7.3).</p>
<table><thead><tr><th>Call (OM A §8.3.7.5)</th><th>When</th></tr></thead><tbody>
<tr><td>"MINIMUM FUEL"</td><td>Committed to land at an aerodrome, and any change to the clearance could mean landing below final reserve.</td></tr>
<tr><td>"MAYDAY MAYDAY MAYDAY FUEL"</td><td>Calculated usable fuel on landing will be below final reserve.</td></tr>
</tbody></table>
<h2>Refuelling and documents</h2>
<p>Jet A-1 is the standard fuel; mixing approved grades within the AFM limits. Refuelling with passengers on board, embarking or disembarking only with the OM A safety measures: cabin crew at stations, exits clear, communication with the refuelling crew, no smoking. Check that the uplift in litres matches the change in kilograms (density).</p>
<h2>Your turn</h2>
""" + decide([
    ("Committed to destination; one more delay vector would make you land below final reserve.", "min", "Declare MINIMUM FUEL: it is not an emergency, it warns ATC."),
    ("Calculated fuel at landing is now below final reserve.", "mayday", "MAYDAY MAYDAY MAYDAY FUEL."),
    ("Fuel used + FOB is 300 kg less than the departure fuel.", "leak", "Suspected leak: apply the QRH fuel leak procedure and land at a suitable aerodrome."),
], {"min": "MINIMUM FUEL", "mayday": "MAYDAY FUEL", "leak": "Fuel leak"}),
takeaways=["Taxi + trip + contingency + alternate + final reserve (+ additional).", "Extra fuel in minutes.",
           "Fuel every 30 min; fuel used + FOB to detect a leak.", "MINIMUM FUEL early; MAYDAY FUEL when below final reserve."],
check=dict(q="Final reserve fuel for a turbine aircraft corresponds to:", options=["10 min at 1,000 ft", "30 min holding at 1,500 ft above the aerodrome", "45 min cruise", "5% of trip fuel"], answer=1, explain="30 min at 1,500 ft."),
),
# 7
dict(title="PL 03 — Meteorology", minutes=12,
objectives=["Build and update the meteorological file.", "Apply the runway limits for crosswind and contamination.", "Avoid thunderstorms, icing, turbulence and windshear."],
body="""
<h2>The meteorological file</h2>
<p>A complete weather file is required before departure: reports and forecasts for departure, destination and alternates, significant weather and wind/temperature charts, SIGMETs and runway condition information (OM A §8.1.4). If the departure is delayed, <strong>update it</strong>: a TAF can change, and a METAR is only valid for the time it describes.</p>
<table><thead><tr><th>Product</th><th>Content</th><th>Validity</th></tr></thead><tbody>
<tr><td>METAR / SPECI</td><td>Observed weather</td><td>30 or 60 min; SPECI for a significant change</td></tr>
<tr><td>TAF</td><td>Aerodrome forecast (BECMG, TEMPO, PROB)</td><td>9 to 30 h</td></tr>
<tr><td>TREND</td><td>Landing forecast added to a METAR</td><td>2 h</td></tr>
<tr><td>SIGMET</td><td>Thunderstorms, severe icing or turbulence, volcanic ash, dust/sand storms</td><td>Up to 4 h (6 h volcanic ash)</td></tr>
</tbody></table>
<p>On the Algerian network: dust and sand storms (visibility can fall within minutes), early-morning fog at coastal aerodromes, high temperatures in the south that reduce performance, and summer thunderstorms over the mountains.</p>
<h2>Runway limits — Dash 8-Q400 (OM B §1.8)</h2>
<table><thead><tr><th>Limit</th><th>Value</th></tr></thead><tbody>
<tr><td>Crosswind, dry or wet</td><td>32 kt</td></tr>
<tr><td>Crosswind, standing water, slush, loose snow</td><td>14 kt</td></tr>
<tr><td>Crosswind, compacted snow</td><td>20 kt</td></tr>
<tr><td>Tailwind (steep approach)</td><td>10 kt (5 kt)</td></tr>
<tr><td>Contaminated runway</td><td>Max 6 cm contaminant, 15 mm water equivalent, up to 6,000 ft; reduced power take-off prohibited</td></tr>
</tbody></table>
<p>B737-800: 33 kt demonstrated crosswind dry, 25 kt wet with good braking, lower for medium or poor braking (OM B 737 §1.8.1.1). Always use the OM B of the aircraft you fly.</p>
""" + fig("microburst", "Microburst: increasing-performance shear followed by decreasing-performance shear.") + """
<h2>Dangerous phenomena</h2>
<table><thead><tr><th>Phenomenon</th><th>Conduct to maintain</th></tr></thead><tbody>
<tr><td>Thunderstorm (CB)</td><td>Avoid by at least 20 NM laterally, upwind side; never fly under a CB; delay take-off or approach.</td></tr>
<tr><td>Icing</td><td>Anti-ice/de-ice per SOP; leave the icing layer; icing speeds.</td></tr>
<tr><td>Turbulence</td><td>Turbulence speed, seat belt sign early, secure the cabin, PA.</td></tr>
<tr><td>Windshear</td><td>Avoid. On encounter: escape manoeuvre, maximum thrust, pitch to the stick shaker, no configuration change (SOP §3.14).</td></tr>
</tbody></table>
<h2>Jet stream, tropopause and de-icing</h2>
<p>The tropopause is at 36,090 ft in ISA, higher over the tropics. Jet streams (above 60 kt) lie just below it, with clear-air turbulence on their edges, especially on the cold side. The B737-800 often cruises near the tropopause; for the Q400 the jet matters through headwinds and turbulence.</p>
<h2>De-icing and in-flight weather</h2>
<p>Ground de-icing and anti-icing follow OM A §8.2.3: the captain is responsible for the <strong>clean aircraft</strong> at take-off, checks the holdover time and confirms the post-treatment check. OM B §4.2.3 states that the Q400 is not operated from airports where ground de-icing is needed — confirm the current policy with Flight Operations.</p>
<p>In flight: VOLMET, ATIS, CCO, weather radar. Make special air reports for severe turbulence, severe icing, windshear and volcanic ash.</p>
<h2>Your turn</h2>
""" + decide([
    ("Q400, runway covered with slush, crosswind 18 kt.", "no", "Above the 14 kt limit for slush: do not take off or land on that runway."),
    ("CB 10 NM ahead on the approach path, moving towards the aerodrome.", "no", "Avoid by 20 NM: hold clear or delay the approach."),
    ("Q400, dry runway, crosswind 25 kt.", "go", "Within the 32 kt dry runway limit."),
], {"go": "Within limits — go", "no": "Not acceptable"}),
takeaways=["Update the weather file when the departure is delayed.", "Know the OM B crosswind and contamination limits.",
           "Avoid CBs by 20 NM; never fly under one.", "Windshear: escape manoeuvre, no configuration change."],
check=dict(q="Q400 maximum crosswind on compacted snow:", options=["14 kt", "20 kt", "25 kt", "32 kt"], answer=1, explain="OM B §1.8."),
),
# 8
dict(title="PL 04 — Operating Minima and Aerodrome Categories", minutes=12,
objectives=["Apply take-off and landing minima.", "Distinguish DA and MDA, precision and non-precision approaches.", "Apply the aerodrome category qualification rules of OM C."],
body="""
<h2>Definitions</h2>
<p>Meteorological minima are the RVR/visibility and ceiling below which an operation may not start or continue. The applicable minimum is always the <strong>highest</strong> of the aerodrome, operator and crew/aircraft values (OM A §8.1.3, OM C section 2).</p>
""" + cards([
    ("DA / DH", "Decision altitude / height", "On a precision or 3D approach, the point where the go-around must start if the required visual reference is not established."),
    ("MDA / MDH", "Minimum descent altitude", "On a non-precision (2D) approach, the level below which you may not descend without visual reference. A floor, not a level-off altitude in CDFA."),
    ("RVR", "Runway visual range", "The distance the pilot can see the runway markings or lights along the runway."),
    ("CMV", "Converted met visibility", "Visibility converted to an RVR value when RVR is not available."),
]) + fig("minima", "Decision point on a precision approach (DA) and on a non-precision approach (MDA, MAPt).") + """
<h2>Aircraft categories (OM C §2.3)</h2>
<table><thead><tr><th>Category</th><th>VAT (kt)</th><th>Company aircraft</th></tr></thead><tbody>
<tr><td>B</td><td>91–120</td><td>Dash 8-Q400 (check OM C §2.3)</td></tr>
<tr><td>C</td><td>121–140</td><td>B737-800</td></tr>
</tbody></table>
<p>The category fixes the circling minima and the protected area of the procedure.</p>
<h2>Take-off minima and take-off alternate</h2>
<p>Take-off minima are published in OM C and on the charts, depending on runway lighting and markings. A <strong>take-off alternate</strong> is required when the departure aerodrome cannot be used for a return; it must be within the OM A §8.1.2.2 distance (one hour at one-engine-inoperative cruise speed is the EASA standard for a twin) with weather at or above landing minima.</p>
<h2>Approaches and visual manoeuvres</h2>
<ul><li>ILS CAT I: DH not lower than 200 ft, RVR not less than 550 m (EASA standard; company values in OM C).</li>
<li>Non-precision (VOR, NDB, RNP LNAV): fly a continuous descent final approach (CDFA).</li>
<li>RNP APCH LNAV/VNAV (B737-800): flown to a DA.</li>
<li>Circling: keep the runway in sight within the protected area. Visual reference lost: turn towards the landing runway and fly the missed approach.</li>
<li>Better approach lighting (FALS 720 m or more) reduces the required RVR; IALS, BALS and NALS need more.</li></ul>
<p><strong>Low visibility:</strong> the Q400 is certified CAT I only; low visibility procedures do not apply (OM B §1.2, SOP §1.35). B737-800 operations include CAT II/IIIA and low visibility take-off, with the specific course of OM D §2.5.11.1.5.</p>
<h2>Aerodrome categories (OM C §11)</h2>
<ul><li>Aerodromes are classed A, B or C by approach aids, performance limits and other difficulties.</li>
<li><strong>Category B:</strong> instruction or programmed self-study, certified before use.</li>
<li><strong>Category C:</strong> instruction plus observer practice or approved simulator training.</li>
<li>Certificates are kept in the crew file (OM D §2.1.8.6.4.13). Each pilot must operate to desert zones and category B/C aerodromes at least every 12 months, otherwise a refresher module applies (OM A §2.2.1.1).</li></ul>
<p>The captain alone decides to start an approach and to continue below DA/MDA.</p>
<h2>Your turn</h2>
""" + decide([
    ("RVR falls below the minimum before the final approach fix.", "stop", "Do not continue the approach beyond the approach ban point; hold or divert."),
    ("At DA the approach lights are in sight and the aircraft is stable.", "cont", "Required visual reference established: continue."),
    ("Circling at night: you lose sight of the runway.", "ga", "Turn towards the landing runway and fly the missed approach."),
], {"cont": "Continue", "ga": "Go around", "stop": "Do not continue"}),
takeaways=["The highest of aerodrome, operator and crew/aircraft minima applies.", "DA is a decision point; MDA is a floor.",
           "Q400 CAT I only; B737-800 CAT II/IIIA with the OM D course.", "Category B/C aerodromes need a certificate; recency 12 months."],
check=dict(q="A category C aerodrome requires:", options=["Nothing special", "Self-study only", "Instruction plus observer practice or approved simulator training", "A TRE on board"], answer=2, explain="OM C §11."),
),
# 9
dict(title="PL 06 — Mass and Balance", minutes=12,
objectives=["Define the mass limits and the regulated take-off mass.", "Calculate the offered load.", "Check a load sheet and manage last-minute changes and the CG."],
body="""
<h2>Mass definitions</h2>
<table><thead><tr><th>Term</th><th>Definition</th></tr></thead><tbody>
<tr><td>DOM</td><td>Basic empty mass + crew, crew baggage, catering, removable service equipment, potable water.</td></tr>
<tr><td>ZFM</td><td>DOM + traffic load. Limited by MZFM (wing bending).</td></tr>
<tr><td>TOM</td><td>ZFM + take-off fuel. Limited by structural MTOM and by performance.</td></tr>
<tr><td>LM</td><td>TOM − trip fuel. Limited by MLM and landing performance.</td></tr>
</tbody></table>
<p>The <strong>regulated take-off mass</strong> is the lowest of: structural MTOM, performance-limited TOM, MZFM + take-off fuel, MLM + trip fuel.</p>
<h2>Offered load (illustrative values)</h2>
<table><thead><tr><th>Item</th><th>kg</th></tr></thead><tbody>
<tr><td>Structural MTOM</td><td>29 257</td></tr><tr><td>Performance-limited TOM (hot day)</td><td>27 800</td></tr>
<tr><td>MLM + trip fuel (21 319 + 1 400)</td><td>22 719</td></tr><tr><td>MZFM + take-off fuel (25 855 + 2 600)</td><td>28 455</td></tr>
<tr><td><strong>Regulated TOM (lowest)</strong></td><td><strong>22 719</strong></td></tr>
<tr><td>− DOM − take-off fuel (17 600 + 2 600)</td><td>20 200</td></tr><tr><td><strong>Offered traffic load</strong></td><td><strong>2 519</strong></td></tr>
</tbody></table>
<h2>Passengers, baggage and freight</h2>
<ul><li>Passengers by category (adult, child, infant), standard masses from OM A or actual masses when standard values are not appropriate (sports teams, special groups).</li>
<li>Holds classified by fire protection, each with a maximum mass and floor loading.</li>
<li>Freight classified and secured by nets and lashing so it cannot move in turbulence or on landing.</li></ul>
""" + fig("loadsheet", "The captain's load sheet check.") + """
<h2>The load sheet and last-minute changes</h2>
<p>Check identity, load, fuel, limits and CG — then sign. Last-minute changes are limited by OM A §8.1.6: a change above the tolerance in passengers or hold load requires a <strong>new load sheet</strong>. Never take off on figures you have not checked (OM A §1.4.3).</p>
""" + fig("cg", "Centre of gravity envelope (illustrative — use the OM B chart for the aircraft).") + """
<h2>Centre of gravity</h2>
<p>The CG is expressed in % MAC; load sheets use an index (scaled moment). <strong>Forward CG:</strong> more stable, higher stall speed, more tail down-force, higher fuel burn, heavier rotation. <strong>Aft CG:</strong> less stable, lower fuel burn, reduced elevator authority and risk of tail tipping on the ground — on the Q400 watch the boarding sequence. Fuel burn and moving passengers or cargo change the CG in flight.</p>
<h2>Your turn</h2>
""" + scen([
    ("Late passengers", "Six passengers arrive after the load sheet is printed; the change is above the LMC tolerance.", "A new load sheet is required (OM A §8.1.6). Do not take off on figures you have not checked."),
    ("Sports team", "A rugby team of 25 players boards.", "Standard masses may not be appropriate: use actual masses or the OM A values for special groups."),
]),
takeaways=["Regulated TOM = lowest of the structural and performance limits.", "Offered load = regulated TOM − DOM − take-off fuel.",
           "Check identity, load, fuel, limits, CG — then sign.", "LMC above tolerance = new load sheet."],
check=dict(q="Which limit protects wing bending?", options=["MLM", "MZFM", "MTOM", "DOM"], answer=1, explain="Maximum zero fuel mass."),
),
# 10
dict(title="PL 07 — Aerotechnics", minutes=11,
objectives=["Explain load factor and the flight envelope.", "Use the polar curve and the thrust/drag diagram.", "Choose a cruise regime; recognise buffet and Mach limits."],
body="""
<h2>Load factor and design speeds</h2>
<p>The load factor n is lift divided by weight. In a level turn n = 1 / cos(bank): <strong>1.15 at 30°, 1.41 at 45°, 2 at 60°</strong>. The stall speed increases with √n: at 45° bank it is about 19 % higher.</p>
""" + cards([
    ("VA", "Manoeuvring speed", "Full control deflection without exceeding structural limits — one axis at a time."),
    ("VB / VRA", "Turbulence speed", "Protects against stall and structural overload in gusts. Fly it in severe turbulence."),
    ("VMO / MMO", "Maximum operating", "Maximum operating speed / Mach. B737-800: 340 kt / M 0.82."),
    ("VD / MD", "Design dive speed", "Demonstrated in certification — never used in service."),
]) + """
<h2>Flight envelope</h2>
<p>Transport aircraft are certified for +2.5 g / −1 g flaps up. The gust envelope adds the loads from vertical gusts: the faster the aircraft, the higher the load from the same gust. In severe turbulence fly the turbulence speed — not a high one and not a low one.</p>
<h2>Polar curve</h2>
<ul><li><strong>Max L/D:</strong> minimum drag speed VMD — best glide, jet maximum endurance, basis of the driftdown speed.</li>
<li><strong>Minimum power:</strong> maximum endurance for a propeller aircraft (below VMD).</li>
<li><strong>Tangent from the origin:</strong> best range (about 1.32 × VMD for jets).</li></ul>
""" + fig("thrust", "Thrust required (drag) and thrust available.") + """
<h2>Thrust and drag</h2>
<p>Drag is U-shaped: induced drag dominates at low speed, parasite drag at high speed. The excess thrust gives the climb gradient; more mass or altitude reduces it. <strong>Below VMD</strong> the aircraft is on the back of the drag curve: a speed loss increases drag and the speed keeps decreasing — critical close to the ground with an engine failure.</p>
<h2>Cruise and ceilings</h2>
<ul><li>MRC (fuel critical), LRC (about 1 % less range for a few % more speed), economy / cost index (normal B737-800 operation), maximum endurance (holding).</li>
<li>Aerodynamic ceiling (coffin corner), propulsive ceiling (no climb left), optimum altitude (rises as fuel burns). Keep the buffet margin, usually 1.3 g.</li></ul>
<h2>Gradients and Mach</h2>
<p>Air gradient ≈ (thrust − drag) / weight; ground gradient changes with the wind. Thrust used to accelerate cannot be used to climb — which is why the third take-off segment is flown level. Above MMO: Mach buffet and Mach tuck on swept wings.</p>
""",
takeaways=["n = 1/cos(bank); stall speed rises with √n.", "Severe turbulence: turbulence speed.", "Below VMD speed is unstable: hold the target.", "Accelerating costs gradient; keep the buffet margin."],
check=dict(q="Load factor in a level 60° bank turn:", options=["1.15", "1.41", "2", "2.5"], answer=2, explain="1/cos 60° = 2."),
),
# 11
dict(title="PL 09 — Aircraft Performance", minutes=12,
objectives=["Use the take-off speeds and the take-off segments.", "Apply contaminated-runway and reduced-thrust rules.", "Apply en-route and landing requirements and system failure penalties."],
body="""
<h2>Speeds</h2>
""" + cards([
    ("V1", "Decision speed", "The maximum speed to start a rejected take-off, and the minimum speed to continue after an engine failure."),
    ("V2", "Take-off safety speed", "Reached by 35 ft with one engine inoperative."),
    ("VMCG / VMCA", "Minimum control speeds", "On the ground / in the air with the critical engine inoperative."),
    ("VEF", "Engine failure speed", "The speed at which the critical engine is assumed to fail."),
]) + """
<p>Certified data use 50 % of the headwind and 150 % of the tailwind. The performance-limited take-off mass is the lowest of field length, climb, obstacles, tyre speed and brake energy (OM B section 4).</p>
""" + fig("tosegments", "One-engine-inoperative take-off flight path and net path.") + """
<h2>Take-off segments (twin)</h2>
<table><thead><tr><th>Segment</th><th>Configuration</th><th>Minimum gross gradient</th></tr></thead><tbody>
<tr><td>1st</td><td>Gear retracting, take-off flap</td><td>Positive</td></tr>
<tr><td>2nd</td><td>Gear up, take-off flap, V2</td><td>2.4 %</td></tr>
<tr><td>3rd</td><td>Level acceleration, flap retraction</td><td>Level</td></tr>
<tr><td>Final</td><td>Clean, MCT</td><td>1.2 %</td></tr>
</tbody></table>
<p>The net path (gross − 0.8 % for a twin) must clear every obstacle by 35 ft.</p>
<h2>Contaminated runways and reduced thrust</h2>
<table><thead><tr><th>Item</th><th>Dash 8-Q400</th><th>B737-800</th></tr></thead><tbody>
<tr><td>Contaminated runway</td><td>Reduced power prohibited; max 6 cm, 15 mm water equivalent, up to 6,000 ft</td><td>Fixed derate allowed; assumed temperature not allowed; not recommended above 13 mm slush/water or 102 mm dry snow</td></tr>
</tbody></table>
<p><strong>Cancel reduced thrust</strong> when the runway is contaminated (Q400), windshear is suspected, anti-skid is inoperative where required, or any doubt exists. Full thrust after V1 is always permitted.</p>
<h2>En route and landing</h2>
<ul><li>Engine failure in cruise: the net driftdown path clears obstacles by 1,000 ft level and 2,000 ft descending. Know the <strong>critical point</strong> of the route.</li>
<li>Approach climb (OEI, 2.1 % gross) and landing climb (3.2 % gross) limit the landing mass at hot and high aerodromes.</li>
<li>Landing distance factored at dispatch (dry: 60 % of LDA; wet +15 %; turboprop factor in OM A §8.1.2.7).</li>
<li>Reassess the landing distance before 1,000 ft above aerodrome elevation; if the data do not show a safe landing, <strong>do not continue below 1,000 ft</strong> (OM A §8.1.2.11). Report braking action when worse than reported.</li></ul>
<h2>System failures</h2>
<p>Anti-skid inoperative, spoilers, speed brakes or flaps change take-off and landing distances: always use the OM B and MEL data. On hot days in the south the climb limit often decides the payload.</p>
<h2>Your turn</h2>
""" + decide([
    ("Q400, runway with 4 mm of slush, crew planned reduced power.", "full", "Reduced power is prohibited on a contaminated runway on the Q400: full power."),
    ("Windshear reported on departure, B737-800, assumed temperature planned.", "full", "Cancel reduced thrust when windshear is suspected."),
    ("Dry runway, no threats, performance margin available.", "red", "Reduced thrust is allowed and saves engine life."),
], {"red": "Reduced thrust OK", "full": "Full / rated thrust"}),
takeaways=["V1: before it you may stop; after it you go.", "Net path clears obstacles by 35 ft; the 2nd segment often limits.",
           "No reduced power on a contaminated runway (Q400).", "Reassess landing distance before 1,000 ft."],
check=dict(q="Minimum gross gradient in the 2nd segment for a twin:", options=["Positive", "1.2 %", "2.4 %", "3.2 %"], answer=2, explain="2.4 %."),
),
# 12 ===================================================================== MODULE 4 — IN-FLIGHT MANAGEMENT
dict(title="PL 05 — Navigation", minutes=12,
objectives=["Use navaids and know their errors.", "Apply altimetry rules and cold temperature corrections.", "Calculate ETP and PNR; manage RVSM and TCAS."],
body="""
<h2>Navigation systems</h2>
<table><thead><tr><th>System</th><th>Main errors</th></tr></thead><tbody>
<tr><td>VOR</td><td>Site and propagation errors, scalloping, cone of confusion overhead</td></tr>
<tr><td>DME</td><td>Slant range error close to the station</td></tr>
<tr><td>ADF/NDB</td><td>Night effect, thunderstorms, coastal and mountain effect</td></tr>
<tr><td>ILS</td><td>False glide slopes above the true path; protect the critical areas</td></tr>
<tr><td>IRS</td><td>Drift with time (up to about 2 NM/h); needs correct alignment</td></tr>
<tr><td>GPS</td><td>Geometry, jamming and spoofing; RAIM required for integrity</td></tr>
</tbody></table>
<p><strong>Captain's warning:</strong> GPS jamming and spoofing are reported in the region. Cross-check GPS against conventional navaids and know how to revert to conventional navigation.</p>
<p>Navigation approvals (OM B §1.2): Q400 — RNAV 5, RNP 5, RNAV 1; B737-800 — RVSM, RNAV 5, RNAV 1, RNP 5, RNP 1, RNP APCH (LNAV/VNAV).</p>
<h2>Altimetry</h2>
<ul><li>QNH below the transition altitude; standard 1013.25 hPa above the transition level.</li>
<li>Cold temperature: the true altitude is lower than indicated. Apply the cold temperature correction to minimum altitudes and DA/MDA.</li>
<li>"High to low, look out below." Altimeter checks on the ground and before RVSM (±200 ft between primaries).</li></ul>
""" + fig("etp", "Equal-time point (ETP) and point of no return (PNR).") + """
<h2>ETP and PNR</h2>
<p>The ETP is the point from which the time to continue equals the time to return, calculated with the ground speeds of the scenario (all engines, engine failure, depressurisation). The PNR is the furthest point from which the aircraft can return with the required reserves. Use them on long desert sectors where alternates are far apart.</p>
<h2>RVSM and TCAS</h2>
<p>RVSM (FL290–FL410) needs two independent altimeters, altitude alerting, automatic altitude control and an altitude-reporting transponder. The B737-800 is RVSM approved; the Q400 flies below RVSM levels. Loss of a required system: "unable RVSM due equipment".</p>
<p>TCAS: on a TA, look and prepare; on an RA, follow it promptly and smoothly, inform ATC "TCAS RA", return to the clearance when clear of conflict (SOP §3.12). <strong>Never manoeuvre against an RA</strong>, even against an ATC instruction.</p>
<h2>Your turn</h2>
""" + decide([
    ("TCAS RA \"CLIMB\" while ATC instructs you to descend.", "ra", "Follow the RA, inform ATC."),
    ("GPS position jumps 5 NM; VOR/DME disagrees.", "conv", "Suspect spoofing: revert to conventional navigation and inform ATC."),
    ("Airfield temperature −15 °C, minimum altitudes published for ISA.", "cold", "Apply the cold temperature correction to minimum altitudes and DA/MDA."),
], {"ra": "Follow the RA", "conv": "Revert to conventional nav", "cold": "Correct altitudes"}),
takeaways=["Cross-check GPS; expect jamming.", "Cold temperature: correct the minimum altitudes.", "ETP and PNR on long desert sectors.", "Always follow a TCAS RA."],
check=dict(q="In RVSM the primary altimeters must agree within:", options=["±50 ft", "±100 ft", "±200 ft", "±300 ft"], answer=2, explain="±200 ft."),
),
# 13
dict(title="PL 10 — Procedures and Crew Coordination", minutes=12,
objectives=["Distribute tasks between PF, PM and PIC.", "Run checklists and non-normal procedures with discipline.", "Brief and fly stabilised approaches."],
body="""
<h2>PF, PM, PIC</h2>
<table><thead><tr><th>Role</th><th>Main tasks</th></tr></thead><tbody>
<tr><td>PF</td><td>Flies the aircraft, manages flight path and automation, calls for checklists and configuration changes.</td></tr>
<tr><td>PM</td><td>Monitors, communicates, reads checklists, makes standard calls, challenges deviations.</td></tr>
<tr><td>PIC</td><td>Whatever the seat or role, keeps the overall picture, takes the decisions, redistributes tasks when the workload changes.</td></tr>
</tbody></table>
<p>Normal checklists are called by the PF and read by the PM. For non-normal events the PF calls for memory items and the checklist; the PM carries them out; critical actions are cross-checked (SOP §1.22).</p>
<h2>Briefings</h2>
<table><thead><tr><th>Briefing</th><th>Must contain</th></tr></thead><tbody>
<tr><td>Crew (before duty)</td><td>Captain identity, delays, flight time, weather, turbulence, MEL items, cabin communication, flight deck entry and exit, security password (SOP §2.1, §2.2).</td></tr>
<tr><td>Take-off (PF)</td><td>Technical status and HIL items, runway, mass, power, flaps, speeds, SID, engine-out procedure, acceleration altitude, MSA, rejected take-off criteria, return plan (SOP §2.3).</td></tr>
<tr><td>Approach (before TOD)</td><td>Weather, terrain and MSA, approach type and radio set-up, minima, missed approach, runway condition and landing distance, go-around mass, taxi route, threats (SOP §2.18.1).</td></tr>
</tbody></table>
<p>A good briefing is short, specific and focused on threats.</p>
""" + fig("nonnormal", "Non-normal procedure sequence.") + """
<h2>Failure management method</h2>
<ol><li><strong>Control the aircraft</strong> — decide who is PF; for complex failures consider giving control to the first officer.</li>
<li><strong>Get safe</strong> — safe altitude, terrain clearance, vectors or hold; PAN PAN or MAYDAY; on approach a go-around may be safest.</li>
<li><strong>Identify and apply</strong> — memory items, then the QRH; read the title aloud.</li>
<li><strong>Tidy up</strong> — remaining normal checklists, cabin safety.</li>
<li><strong>Analyse and decide</strong> — nearest suitable airport or continue? Weather, fuel, passengers, services, maintenance (SOP §3.23).</li>
<li><strong>Inform</strong> — cabin crew, passengers, company.</li></ol>
<h2>Stabilised approach (SOP §2.19)</h2>
<p>Stable by <strong>1,000 ft AFE in IMC and 500 ft AFE in VMC</strong>: correct path, speed within tolerance, landing configuration, sink rate not above 1,000 ft/min, power appropriate, briefings and checklists complete. Otherwise go around. No disciplinary action is taken against a crew for a go-around flown to meet these criteria.</p>
<h2>Key SOP events</h2>
<ul><li>TCAS RA: follow it (§3.12). EGPWS warning: autopilot off, go-around power, pitch up to the stick shaker, inform ATC (§3.13).</li>
<li>Pilot incapacitation: PF fails to respond to two deviation calls — the PM takes control (§3.18.1).</li>
<li>Circuit breakers: no in-flight reset unless imperative or QRH-directed; never twice; wait 3 s (§3.11).</li></ul>
<h2>Your turn</h2>
""" + decide([
    ("IMC, 1,000 ft AFE: speed VREF + 25 kt, flaps not yet at landing setting.", "ga", "Not stable at 1,000 ft in IMC: go around."),
    ("VMC, 500 ft AFE: on path, landing configuration, speed VREF + 5 kt, checklist complete.", "land", "Stable: continue."),
    ("The PF does not respond to two deviation calls.", "take", "Assume incapacitation and take control (SOP §3.18.1)."),
], {"land": "Continue", "ga": "Go around", "take": "Take control"}),
takeaways=["PF flies, PM monitors, PIC decides.", "Memory items, QRH, then normal checklists.", "Not stable at 1,000 ft IMC / 500 ft VMC: go around.", "Two unanswered calls: take control."],
check=dict(q="Stabilisation height in IMC:", options=["500 ft AFE", "1,000 ft AFE", "1,500 ft AFE", "DA"], answer=1, explain="SOP §2.19."),
),
# 14
dict(title="PL 11 — Go-Around and Diversion", minutes=12,
objectives=["Fly a go-around with N and N-1 engines.", "Compute holding time and decide hold or divert.", "Plan alternates and conduct the diversion."],
body="""
<h2>Go-around sequence</h2>
<p>The PF flies and calls; the PM sets flaps, checks thrust, calls the positive climb and talks to ATC.</p>
""" + fig("goaround", "Go-around: PF and PM sequence (all engines).") + """
<h2>The go-around</h2>
<p>A go-around is a normal manoeuvre, flown rarely and often under surprise: brief it on every approach and fly it with the same precision every time. N-1: go-around thrust on the live engine, correct rudder and up to 5° bank towards the live engine, the engine-out missed approach routing if published, and watch the terrain — an engine-out go-around climbs slowly.</p>
<p><strong>Captain's warning:</strong> a late go-around (below DA or after touchdown) is the most demanding. Do not retract the gear before a positive climb is confirmed on two indications; do not change configuration in a windshear escape.</p>
<h2>Alternates (OM A §8.1.2)</h2>
<ul><li><strong>Destination alternate</strong> for every IFR flight, unless the flight is under 6 h, two separate runways are available at destination and the weather allows a visual approach from ETA −1 h to ETA +1 h.</li>
<li><strong>Two destination alternates</strong> when the forecast is below minima in that period or weather information is unavailable.</li>
<li><strong>Take-off alternate</strong> when the departure aerodrome cannot be used for a return.</li>
<li><strong>En-route alternate:</strong> where the aircraft can land if a diversion becomes necessary en route (OM C §13.1).</li></ul>
<h2>Holding time available</h2>
<p>(fuel on board − fuel to alternate − final reserve) ÷ holding fuel flow. Example: (2,100 − 700 − 600) / 1,000 kg/h = 0.8 h = <strong>48 minutes</strong>. Set a decision fuel.</p>
""" + fig("holddivert", "Approach not possible at destination: continue holding or divert?") + """
<h2>The diversion decision</h2>
<p>Safety first, then passengers and commercial factors. Compare fuel at arrival, weather and trend, technical status and landing distance, aerodrome (open, runway, approach, fire category, handling, fuel) and people (passenger needs, crew duty time).</p>
<h2>Conducting the diversion</h2>
<ol><li>Inform ATC and obtain a clearance; set and cross-check the new FMS route.</li>
<li>Recalculate fuel at arrival; continue fuel monitoring.</li>
<li>Get the latest weather and runway information at the alternate.</li>
<li>Inform the cabin crew and passengers: reason, new destination, time.</li>
<li>Inform the CCO to arrange handling and passenger assistance.</li>
<li>Brief the new approach; check duty time; plan the next sector.</li></ol>
<h2>Your turn</h2>
""" + decide([
    ("Holding; fog forecast to clear in 20 min; 48 min holding available; alternate weather good.", "hold", "Improvement expected within the holding time and fuel covers alternate + final reserve."),
    ("Holding; weather deteriorating at destination and at the alternate.", "divert", "Divert now while the alternate is still suitable."),
    ("Holding fuel has reached the decision fuel; no ATC estimate.", "divert", "Decision fuel reached: divert."),
], {"hold": "Hold", "divert": "Divert"}, hint="Approach not possible at destination: hold or divert?"),
takeaways=["Brief the go-around on every approach.", "Positive climb on two indications before gear up.", "Compute holding time; set a decision fuel.", "Divert early; inform ATC, cabin, passengers and the CCO."],
check=dict(q="FOB 2,400 kg, 800 kg to the alternate, final reserve 600 kg, holding 1,000 kg/h. Holding time available:", options=["30 min", "60 min", "80 min", "100 min"], answer=1,
           explain="(2,400 − 800 − 600) / 1,000 = 1 h."),
),
# 15 ===================================================================== MODULE 5 — ABNORMAL OPERATIONS
dict(title="PL 12 — Engine Failure", minutes=12,
objectives=["Decide correctly before and after V1.", "Fly the engine-out take-off path and treat the failure.", "Analyse an in-flight engine failure and prepare the N-1 approach."],
body="""
<h2>Golden rules</h2>
<ul><li>Fly the aircraft first: attitude, rudder, speed.</li>
<li>No action below 400 ft except gear up (unless the SOP specifies otherwise).</li>
<li>Identify the failed engine on <strong>two indications</strong> before any action on a lever or switch.</li>
<li>One failure, one procedure, one pilot flying.</li></ul>
""" + fig("rto", "Rejected take-off decision band (Q400 SOP §2.3 / §3.1).") + """
<h2>Engine failure on take-off</h2>
<p><strong>Below 80 kt (Q400):</strong> reject for any master caution or warning, loss of directional control, runway incursion or any reason affecting safety. <strong>80 kt to V1:</strong> reject only for fire or fire warning, engine failure, predictive windshear warning, or an aircraft unsafe or unable to fly. <strong>At or above V1:</strong> continue.</p>
<p>B737-800 (SOP §2.4.2): from 80 kt to V1, major malfunctions only — engine failure or fire, fire warning, windshear warning, runway incursion, any event affecting safety. Brief the criteria for the aircraft you fly.</p>
<p>The captain calls "ABORT". The left-seat pilot takes control at about 50 kt if the PF is in the right seat.</p>
""" + fig("afterv1", "After V1: from rotation to the decision.") + """
<h2>After V1</h2>
<p>Rotate at VR to the engine-out attitude, keep the heading with rudder, gear up with positive climb, fly V2 (V2 + 10 maximum) and the engine-out routing to the acceleration altitude; accelerate, retract flaps, MCP, then the QRH (engine failure, fire or severe damage). MAYDAY or PAN, intentions, NITS briefing to the cabin.</p>
<h2>Engine failure in flight</h2>
<ul><li>Control the path: MCP, speed; above the OEI ceiling start a driftdown; inform ATC.</li>
<li>Checklist: identify, memory items, QRH; relight only if the QRH allows and there is no damage.</li>
<li>Analyse: status, weather, terrain and MSA, OEI ceiling, fuel, distance to suitable aerodromes; decide to continue or divert.</li></ul>
<h2>N-1 approach and landing</h2>
<p>Modify the arrival briefing: approach speed, landing flap per QRH, rudder trim, power changes, N-1 go-around technique; check landing distance OEI and the go-around gradient. Anticipate a second problem: fuel imbalance, hydraulic or electrical loss.</p>
<h2>Your turn</h2>
""" + decide([
    ("Q400, 65 kt: master caution for a minor system.", "stop", "Below 80 kt: reject for any master caution or warning."),
    ("Q400, 110 kt (V1 120 kt): master caution, non-critical item.", "go", "Between 80 kt and V1 reject only for fire, engine failure, predictive windshear or aircraft unsafe."),
    ("Q400, 115 kt (V1 120 kt): engine failure.", "stop", "Engine failure before V1: reject."),
], {"stop": "ABORT", "go": "Continue"}, hint="Rejected take-off: abort or continue?"),
takeaways=["Before V1 stop; after V1 go.", "Identify on two indications.", "V2 and the engine-out routing; nothing below 400 ft except gear.", "Brief the N-1 approach and go-around."],
check=dict(q="After an engine failure after V1, the target speed in the climb is:", options=["VREF", "V2 (V2 + 10 maximum)", "VMCA", "Green dot"], answer=1, explain="V2 to V2 + 10."),
),
# 16
dict(title="PL 15 and PL 16 — Landing Gear and High-Lift Device Failures", minutes=13,
objectives=["Manage gear retraction and extension failures.", "Apply gear-down flight effects.", "Manage flap/slat failures and fly a flapless landing."],
body="""
<h2>Gear retraction failure (PL 15)</h2>
<p>Fly the aircraft below VLE, then troubleshoot with the QRH: indications, WOW logic, hydraulics, circuit breakers. Do not cycle the gear repeatedly.</p>
""" + fig("gearretract", "Gear will not retract: can the flight continue gear down?") + """
<h2>Gear-down flight</h2>
<table><thead><tr><th>Effect</th><th>Consequence</th></tr></thead><tbody>
<tr><td>Speed limited to VLE</td><td>Longer flight: check duty time.</td></tr>
<tr><td>Drag increased</td><td>Fuel burn much higher — use OM B gear-down data.</td></tr>
<tr><td>Ceiling reduced</td><td>Lower practical and OEI ceiling: check the MSA on the whole route.</td></tr>
<tr><td>Climb gradient reduced</td><td>Take-off, go-around and N-1 limits change.</td></tr>
</tbody></table>
""" + fig("gearext", "Gear extension failure: crew actions.") + """
<h2>Abnormal landing</h2>
<ul><li><strong>Nose gear not locked:</strong> aft CG if possible, land on the mains, hold the nose up, lower it gently; minimum braking.</li>
<li><strong>One main gear not locked:</strong> land on the side of the good gear, keep the wing up with aileron, stay straight; prepare for evacuation.</li>
<li><strong>All gear up:</strong> long approach, emergency services alerted, flaps as QRH, gentle touchdown, shut down as QRH, evacuate.</li></ul>
<p>Cabin: <strong>NITS</strong> to the senior cabin crew (nature, intentions, time, special instructions), brace position, exits assigned; coordinate with ATC and rescue services.</p>
""" + fig("flapretract", "Flaps/slats will not retract: continue or return?") + """
<h2>Flap and slat failures (PL 16)</h2>
<ul><li>Respect VFE for the actual flap position; troubleshoot with the QRH (asymmetry, jam, hydraulic or electrical cause).</li>
<li>Extension failure <strong>on the ground</strong>: the take-off configuration cannot be set — back to the stand, call maintenance.</li>
<li>Extension failure in approach: QRH, recompute VREF and landing distance with the QRH factors; consider a longer runway or a diversion.</li>
<li>Alternate flap extension is slower: start early on a long final.</li></ul>
""" + fig("flapless", "Effect of a flapless landing on speed, distance and attitude (proportions illustrative).") + """
<h2>Flapless landing</h2>
<p>Higher speed, flatter attitude, longer roll and tail-strike risk. Choose the longest runway, stabilise early on a longer and flatter final, small flare without holding off, maximum reverse and braking as required, and brief the flapless go-around (no flap selection unless the QRH says so).</p>
<h2>Your turn</h2>
""" + scen([
    ("Gear will not retract", "After take-off from a coastal aerodrome, the gear will not retract; the weather at departure is good and the route crosses mountains with icing forecast.", "Return to departure: icing and terrain are not compatible with gear-down flight. Stay below VLE, apply the QRH, inform ATC, cabin and CCO."),
    ("Three green?", "After alternate extension, one green light is missing.", "Confirm with the second indication system; ask for a visual check by a low pass; prepare cabin and rescue services."),
    ("Flaps at taxi", "During taxi the flaps do not extend to the take-off setting.", "Back to the stand: the take-off configuration cannot be set. Call maintenance."),
]),
takeaways=["Fly first, below VLE / VFE; troubleshoot with the QRH.", "Gear-down flight: more fuel, lower ceiling.", "Alternate extension exactly as the QRH; verify three green.", "Flapless: higher speed, long roll, tail-strike risk."],
check=dict(q="A flap extension failure is found during taxi before take-off. The captain:", options=["Takes off flapless", "Returns to the stand and calls maintenance", "Uses the alternate system and departs", "Asks ATC for a longer runway"], answer=1, explain="The take-off configuration cannot be set."),
),
# 17
dict(title="PL 17 — Pressurisation Failure, Oxygen and Hypoxia", minutes=12,
objectives=["Plan an unpressurised flight.", "Recognise hypoxia.", "Fly the emergency descent and diversion."],
body="""
<h2>Planned unpressurised flight</h2>
<p>With the pressurisation inoperative (MEL), plan at or below 10,000 ft cabin altitude, on a route where the minimum safe altitudes allow it. Fuel burn at low level is much higher: recompute the whole fuel plan. Icing and turbulence are more frequent at low level. Inform ATC, cabin crew and passengers.</p>
<h2>Failure on the ground or after take-off</h2>
<p>On the ground: analyse with maintenance, apply the MEL, decide to fly unpressurised or delay. After take-off: stop the climb, level at a safe altitude (10,000 ft or below if possible), apply the QRH, then return or continue at low level if fuel, weather and terrain allow.</p>
<h2>Oxygen (OM A §8.8, OM B §10.4)</h2>
<ul><li>Crew use oxygen continuously when the cabin altitude exceeds 10,000 ft for more than 30 minutes, and at all times above 13,000 ft (OM A §8.8.1.1).</li>
<li>The crew oxygen system has a minimum dispatch pressure: check it at preflight.</li></ul>
<h2>Hypoxia</h2>
<table><thead><tr><th>Altitude</th><th>Time of useful consciousness</th></tr></thead><tbody>
<tr><td>FL250</td><td>3 to 5 min</td></tr><tr><td>FL300</td><td>1 to 2 min</td></tr><tr><td>FL350</td><td>30 to 60 s</td></tr><tr><td>FL400</td><td>15 to 20 s</td></tr>
</tbody></table>
<p>Symptoms: euphoria, impaired judgement, slow reactions, headache, cyanosis, tunnel vision, tingling. Hypoxia is insidious — the victim rarely notices it. In a rapid decompression the time of useful consciousness is roughly halved.</p>
""" + fig("descent", "Rapid depressurisation and emergency descent profile.") + fig("emdescent", "Emergency descent: crew actions.") + """
<h2>Emergency descent</h2>
<p><strong>Masks on, 100 %, communication</strong>; memory items; if the cabin altitude cannot be controlled, start the emergency descent at once (SOP §3.8); heading change as appropriate, maximum safe speed (lower if damage is suspected); MAYDAY, squawk 7700; passenger signs and PA; level at 10,000 ft or MSA if higher; senior cabin crew report after level-off; divert with fuel recomputed for low level.</p>
<p><strong>Captain's warning:</strong> over mountainous terrain the MSA has priority over 10,000 ft. Structural damage may limit the speed.</p>
<h2>Your turn</h2>
""" + scen([
    ("Slow leak", "In cruise at FL250 the cabin altitude climbs slowly; the first officer seems euphoric and slow to answer.", "Treat it as hypoxia: masks on, 100 %, then the pressurisation QRH and, if the cabin altitude cannot be controlled, the emergency descent."),
    ("Mountains", "Rapid depressurisation over terrain with an MSA of 13,000 ft.", "Descend to the MSA, not to 10,000 ft. Passengers have oxygen for the time needed; plan the route to lower terrain."),
]),
takeaways=["Unpressurised: at or below 10,000 ft cabin, fuel for low level.", "Hypoxia is insidious: react to the first signal.", "Masks first, then communicate, then descend.", "MAYDAY, 7700; level at 10,000 ft or MSA."],
check=dict(q="Approximate time of useful consciousness at FL350:", options=["3 to 5 min", "1 to 2 min", "30 to 60 s", "5 s"], answer=2, explain="30 to 60 seconds."),
),
# 18 ===================================================================== MODULE 6 — SEVERE EMERGENCIES, SECURITY AND RESCUE
dict(title="PL 13 — Rejected Take-Off and Evacuation", minutes=12,
objectives=["Execute the rejected take-off and the post-stop assessment.", "Decide whether to evacuate.", "Order and lead an evacuation."],
body="""
<h2>V1 and the causes of a rejected take-off</h2>
<p>V1 is the speed by which the decision to stop must have been taken and the first stopping action applied. Stopping after V1 is likely to overrun the runway.</p>
<table><thead><tr><th>Cause</th><th>Typical decision</th></tr></thead><tbody>
<tr><td>Engine failure</td><td>Below V1 stop; at or above V1 continue</td></tr>
<tr><td>Fire or fire warning</td><td>Below V1 stop</td></tr>
<tr><td>Predictive windshear warning</td><td>Below V1 stop</td></tr>
<tr><td>Tyre burst</td><td>Low speed stop; high speed usually continue unless severe vibration or loss of control</td></tr>
<tr><td>Runway incursion</td><td>Stop if a collision risk exists</td></tr>
</tbody></table>
<h2>Executing the rejected take-off</h2>
<ol><li>The captain calls <strong>"ABORT"</strong>.</li>
<li>Power levers idle, maximum braking (or autobrake RTO), reverse as required; keep the centre line.</li>
<li>PM monitors deceleration, calls speeds, informs ATC.</li>
<li>Assess: fire? damage? hot brakes? evacuation needed?</li>
<li>PA "Attention crew at stations" to hold the cabin; then ATC, cabin crew, passengers.</li>
<li>RTO/QRH checklist; brake cooling; maintenance.</li></ol>
""" + fig("evacuate", "After the stop: evacuate or remain on board?") + """
<h2>When to evacuate</h2>
<p>Evacuate when staying on board is more dangerous than leaving: uncontrolled fire, smoke in the cabin, major structural damage or fuel leak with fire risk, after a forced landing or ditching. A precautionary disembarkation by stairs is preferred when time allows — evacuations cause injuries. Hot brakes only: keep passengers on board and call the fire services.</p>
<h2>How to evacuate (SOP chapter 4, OM B section 11)</h2>
<ol><li>Parking brake; engines shut down; fire handles as required; inform ATC and fire services.</li>
<li>Evacuation checklist.</li>
<li><strong>"EVACUATE, EVACUATE, EVACUATE"</strong> on the PA, with the side to use if one side is unsafe.</li>
<li>Cabin crew open usable exits and direct passengers away from the aircraft.</li>
<li>Flight crew take the required equipment, check the cabin if possible, leave last and account for everyone.</li></ol>
<p>The captain's authority is absolute during an evacuation: orders short, loud and unambiguous. Leave the bags; keep passengers away from engines and fire.</p>
<h2>Your turn</h2>
""" + decide([
    ("After an RTO the left engine fire warning persists after both agents.", "evac", "Uncontrolled fire: evacuate, using the right side."),
    ("After a high-speed RTO the brakes are hot; no fire.", "stay", "Keep passengers on board, call the fire services, wait."),
    ("After an RTO, smoke is reported in the cabin.", "evac", "Smoke in the cabin: evacuate."),
], {"evac": "Evacuate", "stay": "Remain on board"}),
takeaways=["V1 is the last moment to start stopping.", "The captain calls ABORT and EVACUATE.", "After the stop: hold the cabin, assess, decide.", "Evacuate when staying is more dangerous than leaving."],
check=dict(q="After a rejected take-off, the first PA call is:", options=["\"Evacuate, evacuate\"", "\"Attention crew at stations\"", "\"Cabin crew disarm doors\"", "No PA"], answer=1, explain="It holds the cabin while the captain assesses."),
),
# 19
dict(title="PL 14 — Fire Management", minutes=11,
objectives=["Apply the engine fire procedure.", "Coordinate flight crew and cabin crew on a cabin fire.", "Manage a landing gear or brake fire and use distress messages correctly."],
body="""
<h2>Emergency protocol</h2>
<p>Any fire on board is an emergency: MAYDAY, nearest suitable aerodrome, land as soon as possible. A cabin fire can become uncontrollable within minutes; a fire that is "out" may restart.</p>
<table><thead><tr><th>Message</th><th>Use</th></tr></thead><tbody>
<tr><td>MAYDAY ×3</td><td>Grave and imminent danger, immediate assistance required (fire, severe damage).</td></tr>
<tr><td>PAN PAN ×3</td><td>Urgent situation, no immediate assistance (sick passenger, minor failure).</td></tr>
<tr><td>SÉCURITÉ ×3</td><td>Safety information.</td></tr>
</tbody></table>
<h2>Engine fire in flight</h2>
<ol><li>Fly: PF keeps control; above 400 ft unless the SOP differs.</li>
<li>Identify: fire warning and engine confirmed by both pilots.</li>
<li>Memory items: power lever idle, condition/fuel lever off, fire handle pulled, first agent (as QRH).</li>
<li>If the warning persists after the QRH time: second agent.</li>
<li>Fire persists after both agents: land immediately at the nearest suitable aerodrome; prepare evacuation.</li>
<li>MAYDAY, NITS to the cabin, PA; fire services on landing.</li></ol>
<h2>Cabin fire and smoke</h2>
<table><thead><tr><th>Flight crew</th><th>Cabin crew</th></tr></thead><tbody>
<tr><td>Masks and goggles, 100 %, communication</td><td>Locate the source; alert the flight deck</td></tr>
<tr><td>Smoke/fumes QRH; isolate the source</td><td>Fight the fire: extinguisher, PBE, team roles</td></tr>
<tr><td>MAYDAY; descend; nearest suitable aerodrome</td><td>Move passengers away; wet cloths; report every 2–3 min</td></tr>
<tr><td>Prepare landing and possible evacuation</td><td>Prepare the cabin for landing and evacuation</td></tr>
</tbody></table>
<p><strong>Captain's warning:</strong> if the fire is not confirmed out and under control, land immediately — do not wait for a better aerodrome. Toilet and oven fires are common: check them first.</p>
<h2>Landing gear and brake fire</h2>
<p>May follow an RTO or heavy braking. In flight: QRH (often gear down to cool, within limits). On the ground: stop, inform ATC and fire services, keep passengers on board away from the wheels unless fire spreads, then evacuate on the side away from the fire.</p>
<p>Know every extinguisher (Halon for cabin, electrical and fuel fires; water for paper and fabric), the PBE and the crash axe. Report the event in the technical log and the company reporting system.</p>
<h2>Your turn</h2>
""" + scen([
    ("Oven fire", "The senior cabin crew reports smoke from a galley oven, now out, 45 min from destination; a suitable aerodrome is 15 min away.", "MAYDAY, divert to the nearest suitable aerodrome. A fire that is out may restart; get reports every 2–3 min and prepare the cabin."),
    ("Second agent", "Engine fire warning still on 30 s after the first agent.", "Discharge the second agent as the QRH. If the fire persists, land immediately and prepare an evacuation."),
]),
takeaways=["Fire = MAYDAY.", "Engine fire: identify, memory items, second agent if needed.", "Cabin fire: masks, descend, divert, land as soon as possible.", "Not confirmed out: land immediately."],
check=dict(q="Which extinguisher for an electrical fire in the cabin?", options=["Water", "Halon", "Either", "None — cut power only"], answer=1, explain="Halon for cabin, electrical and fuel fires."),
),
# 20
dict(title="PL 18 — Forced Landing and Ditching", minutes=11,
objectives=["Identify situations that may force a landing off-aerodrome.", "Plan the glide and choose the site and heading.", "Lead impact, evacuation and survival."],
body="""
<h2>Prior reflection</h2>
<p>A forced landing or ditching follows a catastrophic event: loss of all engines (fuel starvation, volcanic ash, contaminated fuel), uncontrollable fire or major structural damage. Prepare for it during flight preparation: terrain, sea crossings, emergency fields and the equipment on board.</p>
""" + fig("forcedlanding", "Forced landing sequence.") + """
<h2>Forced landing</h2>
<p>Best glide speed; distance available = height × glide ratio. Choose a civil or military field first, otherwise a clear field into wind, clear of obstacles. MAYDAY with position, intentions and persons on board; squawk 7700. NITS to the senior cabin crew; brace position; exits assigned. Configure as the QRH; fuel and electrics off before impact as the QRH. "BRACE, BRACE" at the time in the QRH (about 500 ft). After: evacuation, rescue organisation, headcount.</p>
""" + fig("ditching", "Choosing the ditching heading relative to the swell and wind.") + """
<h2>Ditching</h2>
<ul><li>MAYDAY with position; life jackets on — <strong>not inflated inside the cabin</strong>.</li>
<li>Land parallel to the primary swell, on the crest or the back of a swell; with strong wind, compromise towards a headwind.</li>
<li>Gear up, flaps as QRH, minimum safe speed, nose-up attitude as QRH; ditching switch if fitted.</li>
<li>Expect more than one impact. Evacuate through exits above the waterline; rafts and slides; ELT activated; keep the group together.</li></ul>
<h2>Post-impact leadership</h2>
<p>Clear orders, simple tasks, constant information. First aid, shelter, signalling (ELT, flares, mirror), headcount, and stay with the aircraft unless danger forces otherwise. The calm of the captain becomes the calm of the crew.</p>
""",
takeaways=["Think about forced landing and ditching during preparation.", "Best glide, choose the site early, MAYDAY.", "Ditch parallel to the swell, gear up.", "Brace call at the right time; lead evacuation and survival."],
check=dict(q="When ditching, the aircraft should touch down:", options=["Into the swell", "Parallel to the primary swell", "Across the wind always", "With gear down"], answer=1, explain="Parallel to the swell, on the crest or back."),
),
# 21
dict(title="PL 19 — Safety and Rescue Equipment", minutes=10,
objectives=["State the equipment required for high-altitude, overwater and desert flights.", "Locate and use the emergency equipment.", "Coordinate special procedures with the cabin crew."],
body="""
<h2>Regulations and provisioning</h2>
<table><thead><tr><th>Flight environment</th><th>Additional equipment</th></tr></thead><tbody>
<tr><td>High altitude</td><td>Crew and passenger oxygen as OM A §8.8; PBE for crew.</td></tr>
<tr><td>Overwater</td><td>Life jackets for all; life rafts beyond the regulatory distance from land; survival ELT.</td></tr>
<tr><td>Desert</td><td>Survival equipment for the area (water, signalling, first aid); ELT.</td></tr>
</tbody></table>
<h2>Doors, exits and equipment</h2>
<p>Know the classification of every door and exit, normal and emergency operation, emergency lighting and floor path marking, and the procedure when an exit is unavailable (MEL seat restrictions). OM B section 10 gives the locations on the Q400.</p>
""" + cards([
    ("Oxygen", "", "Quick-donning crew masks (100 % and emergency pressure), passenger masks, portable bottles. Check crew pressure at every preflight."),
    ("Fire extinguishers", "", "Halon for cabin, electrical and fuel fires; water for paper and fabric. Know the location of each one."),
    ("ELT", "121.5 / 406 MHz", "Automatic on impact (fixed) and portable survival units."),
    ("Doctor's kit", "", "Used by a qualified person, with the captain's approval and a report."),
]) + """
<h2>Coordination</h2>
<p>Before flight: equipment checks by flight and cabin crew, briefing on special items. In flight: cabin contact every 30 minutes (15 at night).</p>
<ul><li><strong>Refuelling with passengers on board:</strong> cabin crew at doors, exits clear, signs on, communication with the refueller, ready to evacuate.</li>
<li><strong>Pilot incapacitation:</strong> take control, call the cabin crew to secure the pilot, declare an emergency, land at the nearest suitable aerodrome (SOP §3.18).</li>
<li><strong>Unexpected mask drop:</strong> check the cabin altitude; if normal, reassure passengers and inform maintenance.</li>
<li><strong>Stretcher passenger:</strong> seat removal, position, medical escort, oxygen and the captain's acceptance.</li></ul>
""",
takeaways=["Know the equipment for altitude, sea and desert.", "Know every item location from the arming plan.", "Check crew oxygen at every preflight.", "Coordinate with standard words and NITS."],
check=dict(q="Cabin crew contact the flight deck at night every:", options=["5 min", "15 min", "30 min", "60 min"], answer=1, explain="30 min by day, 15 min at night."),
),
# 22
dict(title="PL 20 — Special Flights, Dangerous Goods and Security", minutes=12,
objectives=["Prepare VIP and special flights.", "Check dangerous goods documents and the NOTOC.", "Apply security rules and the unlawful interference priorities."],
body="""
<h2>Special flights</h2>
<p>Flights where the passengers or freight need specific handling or regulations: VIP, dangerous goods, medical, or particular security measures. Same safety rules, extra preparation: aircraft and crew selected and briefed early, flight plan and notifications, protocol times. Armed persons only as authorised (OM A sections 9 and 10); the captain is informed of armed persons and their seats.</p>
<h2>Dangerous goods (OM A section 9)</h2>
<table><thead><tr><th>Classes</th><th></th><th></th></tr></thead><tbody>
<tr><td>1 Explosives</td><td>2 Gases</td><td>3 Flammable liquids</td></tr>
<tr><td>4 Flammable solids</td><td>5 Oxidisers, organic peroxides</td><td>6 Toxic and infectious</td></tr>
<tr><td>7 Radioactive</td><td>8 Corrosives</td><td>9 Miscellaneous (lithium batteries, dry ice)</td></tr>
</tbody></table>
<p>The captain receives the <strong>NOTOC</strong> — class, UN number, quantity, hold position — before departure and keeps a copy on board. Reject any damaged or leaking package. In an in-flight incident: apply the drill, inform ATC of the goods carried, report after landing.</p>
<h2>Aviation security (OM A section 10)</h2>
<ul><li>Flight deck door closed during boarding, locked from main door closure until arrival; opened in flight only for authorised persons, identified with the CCTV (OM A §10.1.3.1.1).</li>
<li>Each flying day the captain gives a cockpit security password and an unlawful interference password (SOP §2.2).</li>
<li>Bomb threat: pre-flight security check of cabin, flight deck and external areas; report any unidentified object or untagged bag before boarding; do not touch it; follow the company security programme.</li>
<li>Control access on board and check the authorisation of everyone working on the aircraft.</li></ul>
""" + fig("unlawful", "Unlawful interference: the captain's priorities.") + """
<h2>Unlawful interference</h2>
<p>Keep the flight deck door locked — <strong>never open it under threat</strong>. Inform ATC discreetly: squawk 7500. Land as soon as possible at a suitable aerodrome if safety requires; follow ATC and State instructions; apply company instructions with the cabin crew; report in full afterwards.</p>
<h2>Your turn</h2>
""" + scen([
    ("Suspect bag", "Before boarding, the cabin crew find an untagged bag under a seat.", "Do not touch it. Report it, stop boarding and follow the company security programme with the airport authorities."),
    ("Damaged package", "A dangerous goods package listed on the NOTOC is leaking in the hold before loading.", "Reject it. Damaged or leaking packages are never loaded."),
]),
takeaways=["Special flights: same safety rules, extra preparation.", "NOTOC: class, UN number, quantity, position — kept on board.", "Door locked from door closure to arrival.", "7500; never open the door under threat."],
check=dict(q="Transponder code for unlawful interference:", options=["7500", "7600", "7700", "7000"], answer=0, explain="7500."),
),
# 23 ===================================================================== MODULE 7 — BEING IN COMMAND
dict(title="Fitness, Flight Time Limitations and Fatigue", minutes=10,
objectives=["Apply the fitness rules.", "Apply the flight duty period rules and extensions of OM A section 7.", "Manage fatigue through the SMS."],
body="""
<h2>Fitness (OM A §1.5.7, §7.2.1.2, section 6)</h2>
<ul><li>Do not fly if you know you are unfit or fatigued, if you take medication that affects your abilities, or after alcohol or psychoactive substances.</li>
<li>Blood donation, deep diving, illness and surgery have specific rules (OM A section 6).</li>
<li>Each crew member keeps their medical certificate valid (OM A §2.2.1.1). The captain confirms that the crew is fit and qualified before the flight.</li></ul>
<h2>Flight and duty time (executive order 10-140, OM A section 7)</h2>
<ul><li>Duty may be extended by up to <strong>one hour</strong> if rest is increased by two hours before and after, or by four hours after.</li>
<li>Extensions are limited to <strong>two hours in seven consecutive days</strong> and are not allowed from the sixth sector.</li>
<li>From the third sector the duty limit is reduced by <strong>30 minutes per sector</strong>, up to two hours.</li>
<li>The captain decides an extension (commander's discretion) and reports it.</li></ul>
<h2>Fatigue</h2>
<p>Fatigue is managed through the SMS (OM A §7.4). Report fatigue. Monitor the duty limit as a delay builds up: ATC delays, technical delays and diversions all consume duty time.</p>
<h2>Your turn</h2>
""" + scen([
    ("Tired before duty", "You slept badly and feel unfit before an early report.", "Do not fly: report unfit to the CCO and file a fatigue report through the SMS. Fitness is a personal and legal duty."),
    ("Delay builds up", "A technical delay of 90 minutes on the fourth sector of the day.", "Check the reduced duty limit (−30 min per sector from the third). Decide early with the CCO: extension within the rules, or crew change."),
]),
takeaways=["Unfit or fatigued: do not fly.", "Extension: up to 1 h, max 2 h in 7 days, never from the 6th sector.", "From the 3rd sector: −30 min per sector (max 2 h).", "Report fatigue through the SMS."],
check=dict(q="From which sector is a flight duty extension not allowed?", options=["The 3rd", "The 4th", "The 6th", "The 8th"], answer=2, explain="OM A §7.2.2."),
),
# 24
dict(title="What Changes in Command: Ground Operations, MEL and Fleet Differences", minutes=12,
objectives=["Take responsibility for pushback, taxi, de-icing and delays.", "Accept an aircraft with MEL items.", "Know the Q400 and B737-800 differences that matter to a captain."],
body="""
<h2>Situations that change when you are in command</h2>
<ul><li><strong>Pushback and start:</strong> from the moment the aircraft is ready to move, the captain is responsible (OM A §1.4.2). Clear signal from the ground crew: doors closed, checks complete, area clear (SOP §2.6–2.9).</li>
<li><strong>Taxi and runway incursion:</strong> airport diagram, brief the taxi route, write complex clearances, never stop on a runway, clear the approach path visually before lining up, query ATC if take-off clearance is late (SOP §1.34).</li>
<li><strong>Engine care:</strong> battery cart or APU, taxi on both engines, cabin bleed off for take-off, reverse only when needed, cool the engines before shutdown (SOP §2.29). Use reverse as required when stopping distance is critical (SOP §3.22).</li>
<li><strong>De-icing:</strong> clean aircraft concept, holdover times, post-treatment check by a qualified person (OM A §8.2.3).</li>
<li><strong>Delays:</strong> technical — decide with maintenance control, record in the ATL; ATC — check fuel and duty time; passengers — inform early and honestly; use the company delay codes (OM A §2.8).</li></ul>
""" + fig("loadsheet", "Before you accept the aircraft: every figure checked, then sign.") + """
<h2>The MEL (MEL §II–V, OM A §8.6)</h2>
<p>The MEL does not relieve the commander of deciding that the aircraft is fit. The PIC may require more equipment than the MEL minimum when essential for safety. (O) = operating procedure, (M) = maintenance procedure; repair categories A to D set the repair interval. With several items inoperative, check for interactions and the added workload.</p>
<h2>Fleet notes: runway limits</h2>
<table><thead><tr><th>Item</th><th>Dash 8-Q400</th><th>B737-800</th></tr></thead><tbody>
<tr><td>Max crosswind</td><td>32 kt dry or wet; 14 kt standing water, slush, loose snow; 20 kt compacted snow</td><td>33 kt demonstrated dry; 25 kt wet good braking; lower for medium/poor</td></tr>
<tr><td>Max tailwind</td><td>10 kt (5 kt steep approach)</td><td>10 kt</td></tr>
<tr><td>Contaminated take-off</td><td>Reduced power prohibited; 6 cm; 15 mm; 6,000 ft</td><td>Fixed derate allowed; assumed temperature not allowed</td></tr>
</tbody></table>
<h2>Fleet notes: operations</h2>
<table><thead><tr><th>Item</th><th>Dash 8-Q400</th><th>B737-800</th></tr></thead><tbody>
<tr><td>Low visibility</td><td>CAT I only; LVP not applicable</td><td>CAT II; CAT IIIA runways in OM C; OM D course</td></tr>
<tr><td>Max altitude</td><td>27,000 ft with drop-out system; 25,000 ft without</td><td>41,000 ft; VMO 340 kt / MMO 0.82</td></tr>
<tr><td>RTO 80 kt–V1</td><td>Fire, engine failure, predictive windshear, aircraft unsafe</td><td>Major malfunctions: engine failure or fire, fire warning, windshear warning, runway incursion, safety</td></tr>
<tr><td>Stabilised approach</td><td colspan="2">1,000 ft AFE IMC; 500 ft AFE VMC (SOP Q400 §2.19; SOP 737 §2.21)</td></tr>
<tr><td>Pilot incapacitation</td><td>SOP §3.18.1</td><td>SOP §3.56</td></tr>
</tbody></table>
<p>Always brief the criteria and limits for the aircraft you are flying, and report any difference you find to the training department.</p>
<h2>Your turn</h2>
""" + scen([
    ("Two MEL items", "You accept an aircraft with one pack and the APU inoperative for a hot-day sector to the south.", "Check each MEL item, their interaction (cooling, start, bleed) and the added workload. You may refuse or require more equipment if essential for safety."),
    ("Late take-off clearance", "Lined up, you have waited two minutes without a take-off clearance.", "Query ATC (SOP §1.34): a late clearance may hide a runway incursion or a forgotten aircraft."),
]),
takeaways=["Pushback, taxi and de-icing are now your responsibility.", "The MEL does not decide for you: the PIC may require more.", "Know the fleet differences; brief the aircraft you fly.", "Manage delays with fuel and duty time in mind."],
check=dict(q="The MEL item allows dispatch, but you judge the equipment essential for today's flight. You may:", options=["Not refuse — the MEL decides", "Require the equipment; the PIC may require more than the MEL minimum", "Only refuse with company approval", "Only refuse for (M) items"], answer=1, explain="MEL §II."),
),
# 25
dict(title="The Line Release Check, the 20 Briefings and Your Study Plan", minutes=11,
objectives=["Describe the areas assessed at the line release check and the tolerances.", "Organise the 20 practical briefings PL 01–PL 20.", "Build a personal study plan."],
body="""
<h2>The 20 practical briefings</h2>
<p>During line training you prepare practical briefings and present them to your supervising TRI, who completes and signs them (OM D §2.2.4.4.1, §2.3.6). Each has a knowledge check of ten questions — target <strong>8/10</strong> — and is recorded in the progress booklet.</p>
<table><thead><tr><th>Phase</th><th>Briefings</th></tr></thead><tbody>
<tr><td>1. Operational framework and regulations</td><td>PL 01, PL 08</td></tr>
<tr><td>2. Flight preparation, weather and performance</td><td>PL 02, PL 03, PL 04, PL 06, PL 07, PL 09</td></tr>
<tr><td>3. In-flight management and navigation</td><td>PL 05, PL 10, PL 11</td></tr>
<tr><td>4. Systems failures and abnormal operations</td><td>PL 12, PL 15, PL 16, PL 17</td></tr>
<tr><td>5. Severe emergencies, security and rescue</td><td>PL 13, PL 14, PL 18, PL 19, PL 20</td></tr>
</tbody></table>
<p>The syllabus references ICAO Annex 6 Part I chapter 9 and EASA ORO.FC.205, with laws 98-06 and 19-04, executive decree 06-08, executive order 10-140 and executive decree 20-343. Fleet-specific values always come from OM B, the SOP and the QRH.</p>
<h2>Areas assessed at the line release check (OM D §2.2.4.4.2.2)</h2>
<ul><li>Operational flight preparation and flight deck preparation</li>
<li>Use of checklists and technical announcements</li>
<li>Crew coordination and conduct of the flight</li>
<li>Flight path control and accuracy; quality of manual flying</li>
<li>Respect of task sharing, procedures and instructions</li>
<li>Radio communications, especially in English</li>
<li>Knowledge of the operations manual and documentation</li>
<li>Adaptation to the captain's role; relations with ground staff and handling; treatment of passengers</li></ul>
<p>The examiner observes, takes no part in decisions and does not degrade the aircraft state; at the end, an oral debrief and a check report stating clearly whether you are fit for release as captain (OM D §2.2.4.4.2.3).</p>
<table><thead><tr><th>Parameter</th><th>Tolerance</th><th>With simulated engine failure</th></tr></thead><tbody>
<tr><td>Height</td><td>±100 ft</td><td>±100 ft</td></tr><tr><td>Heading</td><td>±5°</td><td>±10°</td></tr><tr><td>Speed</td><td>±5 kt</td><td>±10 kt</td></tr>
</tbody></table>
<h2>Study plan</h2>
<table><thead><tr><th>Topic</th><th>Source</th><th>Briefing</th></tr></thead><tbody>
<tr><td>Captain duties and authority; fitness, duty time</td><td>OM A §1.4, §1.5, sections 6, 7; SOP §1.11–1.14</td><td>PL 01</td></tr>
<tr><td>Fuel, alternates, diversions</td><td>OM A §8.1.5, §8.1.2, §8.3.7; OM C §13; SOP §1.20</td><td>PL 02, PL 11</td></tr>
<tr><td>Weather, NOTAMs</td><td>OM A §8.1.4, §8.3.8; OM B section 5</td><td>PL 03</td></tr>
<tr><td>Minima, aerodrome categories</td><td>OM A §8.1.3; OM C sections 2, 11, 12</td><td>PL 04</td></tr>
<tr><td>Navigation and altimetry</td><td>OM A §8.3.2, §8.3.3; OM C sections 3, 10</td><td>PL 05</td></tr>
<tr><td>Mass and balance, loading</td><td>OM A §8.1.6, §8.1.10; OM B sections 6, 7</td><td>PL 06</td></tr>
<tr><td>Systems, aerodynamics, performance</td><td>OM B sections 1, 4, 12; FCOM</td><td>PL 07, PL 09</td></tr>
</tbody></table>
<h2>Study plan (continued)</h2>
<table><thead><tr><th>Topic</th><th>Source</th><th>Briefing</th></tr></thead><tbody>
<tr><td>Air traffic regulations</td><td>OM A section 12; OM C §6.1</td><td>PL 08</td></tr>
<tr><td>Procedures, CRM/TEM</td><td>SOP chapters 1–3; OM D §1.5</td><td>PL 10</td></tr>
<tr><td>Engine failure, RTO, evacuation, fire, gear, flaps</td><td>SOP chapters 3, 4; QRH</td><td>PL 12–PL 16</td></tr>
<tr><td>Pressurisation, oxygen, equipment, ditching</td><td>OM B section 10; OM A §8.8; SOP §3.8</td><td>PL 17–PL 19</td></tr>
<tr><td>Dangerous goods, security, special flights</td><td>OM A sections 9, 10</td><td>PL 20</td></tr>
</tbody></table>
<h2>Conclusion</h2>
<p>Command is a change of role. You will be judged on judgement, knowledge, leadership and consistency — not on flying skill alone. Know your manuals, plan early, communicate, ask when in doubt and keep your standards high every day. Passing the course does not guarantee promotion: you must maintain a high standard on the line and in every check.</p>
<p>Practise the ten-question knowledge check of each briefing in the <a href="../../command-upgrade/index.html" target="_blank" rel="noopener">PL 01–PL 20 briefing workbook</a> before you present it to your TRI.</p>
""",
takeaways=["20 briefings in five phases, each signed by the TRI; target 8/10.", "CEL tolerances: ±100 ft, ±5° (±10° OEI), ±5 kt (±10 kt OEI).",
           "The examiner observes and does not intervene.", "Judgement, knowledge, leadership, consistency."],
check=dict(q="CEL heading tolerance with a simulated engine failure:", options=["±5°", "±10°", "±15°", "±20°"], answer=1, explain="OM D §2.2.4.4.2.4."),
),
]

QUESTIONS = [
Q(1, "Line training for a first command lasts at least:", ["15 h / 8 sectors", "30 h / 16 sectors", "45 h / 24 sectors in three phases", "100 h"], 2, "OM D §2.2.4.4.1."),
Q(1, "The flight evaluation of the evaluation course is flown over:", ["2 sectors with 1 TRI", "At least 6 sectors with 3 different TRIs", "4 simulator sessions", "One off-line flight"], 1, "OM D §2.2.2.2."),
Q(1, "Minimum total experience for the B737-800 command course:", ["2,500 h", "3,000 h", "4,000 h, of which 3,500 h multi-pilot", "5,000 h"], 2, "OM D §2.2.1.2."),
Q(1, "A candidate who fails the evaluation course may apply again after:", ["6 months", "1 year", "2 years", "Never"], 2, "OM D §2.2.3."),
Q(1, "The CRM/TEM verification after the CEL is:", ["A second check that can remove the qualification", "A verification, not a check", "Optional", "Flown with a TRE as PF"], 1, "It does not remove the qualification given at the CEL."),
Q(2, "Responsibility for the flight:", ["Can be delegated to the first officer", "Cannot be delegated", "Passes to ATC under radar control", "Passes to the CCO"], 1, "Delegating a task never delegates responsibility."),
Q(2, "The captain's responsibility for passengers and crew begins:", ["At take-off", "From door closure", "At engine start", "At the briefing"], 1, "OM A §1.4.2."),
Q(2, "An ATC clearance that affects the safe conduct of the flight must be:", ["Accepted then reported", "Refused", "Accepted if radar control", "Discussed after landing"], 1, "SOP §1.11."),
Q(2, "After an incident, the captain must:", ["Erase the CVR", "Prevent erasure of the FDR and CVR", "Restart the recorders", "Do nothing"], 1, "OM A §1.4.1.2."),
Q(3, "OM C contains:", ["Fuel policy", "Minima, aerodrome categories and communication failure procedures", "Training syllabus", "Aircraft limitations"], 1, "OM C sections 2, 6, 11."),
Q(3, "A last-minute change above the OM A tolerance requires:", ["A note on the OFP", "A new load sheet", "Captain's verbal approval", "Nothing"], 1, "OM A §8.1.6."),
Q(4, "If the PF does not respond to two deviation calls, the PM:", ["Calls ATC", "Assumes incapacitation and takes control", "Repeats the call", "Calls the cabin"], 1, "SOP §3.18.1."),
Q(4, "A steep authority gradient means:", ["Nobody decides", "The first officer does not dare to speak up", "Good leadership", "A shared decision"], 1, "Balance is needed."),
Q(5, "IFR and VFR describe:", ["The weather", "The flight rules", "The airspace class", "The aircraft equipment"], 1, "IMC/VMC is the weather."),
Q(5, "Radio failure in IMC: the crew keeps:", ["Any level", "The last assigned level and speed for the required time, then the flight-planned profile", "FL100", "The MSA"], 1, "OM C §6.1 / AIP."),
Q(6, "Minimum fuel is:", ["Trip + final reserve", "Taxi + trip + contingency + alternate + final reserve (+ additional)", "Trip + 30 min", "Trip + 10 %"], 1, "OM A §8.1.5."),
Q(6, "\"MINIMUM FUEL\" means:", ["An emergency", "Committed to an aerodrome; any change could mean landing below final reserve", "Below final reserve", "Fuel leak"], 1, "OM A §8.3.7.5."),
Q(6, "For an isolated aerodrome with no alternate, alternate fuel is replaced by:", ["30 min", "1 h of cruise fuel", "2 h of cruise fuel", "Nothing"], 2, "OM A §8.1.2.7."),
Q(6, "Fuel used + fuel on board lower than the departure fuel suggests:", ["Normal burn", "A fuel leak", "A gauge error only", "Tankering"], 1, "Leak check."),
Q(7, "Thunderstorms should be avoided laterally by at least:", ["5 NM", "10 NM", "20 NM", "50 NM"], 2, "Upwind side; never under a CB."),
Q(7, "In a windshear escape, the crew:", ["Retracts flaps", "Keeps the configuration and applies maximum thrust and pitch to the stick shaker", "Lowers the nose", "Extends speed brakes"], 1, "SOP §3.14."),
Q(7, "Q400 crosswind limit with standing water or slush:", ["10 kt", "14 kt", "20 kt", "32 kt"], 1, "OM B §1.8."),
Q(8, "The applicable minimum is:", ["The lowest of aerodrome, operator and crew values", "The highest of aerodrome, operator and crew/aircraft values", "The aerodrome value only", "The ATC value"], 1, "OM A §8.1.3."),
Q(8, "The Q400 is certified for:", ["CAT I only", "CAT II", "CAT IIIA", "CAT IIIB"], 0, "OM B §1.2; LVP not applicable."),
Q(8, "Pilots must operate to category B/C aerodromes and desert zones at least every:", ["3 months", "6 months", "12 months", "36 months"], 2, "OM A §2.2.1.1."),
Q(9, "Offered traffic load =", ["MTOM − DOM", "Regulated TOM − DOM − take-off fuel", "MZFM − DOM", "MLM − trip fuel"], 1, "PL 06."),
Q(9, "An aft CG gives:", ["Higher stall speed", "Lower fuel burn and reduced stability", "Heavier rotation", "More tail down-force"], 1, "Forward CG increases drag and stall speed."),
Q(10, "Below VMD, a speed loss:", ["Reduces drag", "Increases drag, and the speed keeps decreasing", "Has no effect", "Increases thrust"], 1, "Back of the drag curve."),
Q(10, "At 45° bank, the stall speed increases by about:", ["5 %", "19 %", "41 %", "100 %"], 1, "√1.41 ≈ 1.19."),
Q(11, "The net take-off path must clear obstacles by:", ["35 ft", "50 ft", "1,000 ft", "2,000 ft"], 0, "Net = gross − 0.8 % for a twin."),
Q(11, "If the landing data do not show a safe landing, do not continue below:", ["500 ft", "1,000 ft above aerodrome elevation", "DA", "1,500 ft"], 1, "OM A §8.1.2.11."),
Q(11, "Reduced power take-off on a contaminated runway (Q400) is:", ["Allowed", "Prohibited", "Allowed below 3 mm", "Captain's choice"], 1, "OM B §1.8.4."),
Q(12, "A TCAS RA conflicts with an ATC instruction. The crew:", ["Follows ATC", "Follows the RA and informs ATC", "Does nothing", "Asks the cabin"], 1, "SOP §3.12."),
Q(12, "Cold temperature makes the true altitude:", ["Higher than indicated", "Lower than indicated", "Equal", "Unpredictable"], 1, "Apply the correction."),
Q(13, "Memory items are:", ["Called by the PM, done by the PF", "Called by the PF, performed by the PM, critical actions cross-checked", "Done by the captain alone", "Read from the QRH"], 1, "SOP §1.22."),
Q(13, "Circuit breaker reset in flight:", ["Allowed twice", "Only if imperative or QRH-directed, never twice, wait 3 s", "Always allowed", "Only on the ground"], 1, "SOP §3.11."),
Q(14, "Gear up during a go-around only after:", ["400 ft", "Positive climb confirmed on two indications", "Flaps up", "ATC clearance"], 1, "Avoid touching down again."),
Q(14, "A destination alternate is not required when the flight is under 6 h, two separate runways are available, and:", ["The captain agrees", "Visual approach weather from ETA −1 h to ETA +1 h", "The TAF is good at ETA", "ATC agrees"], 1, "OM A §8.1.2.7."),
Q(15, "Q400, between 80 kt and V1, reject for:", ["Any caution", "Fire, engine failure, predictive windshear or aircraft unsafe/unable to fly", "A passenger call", "A minor light"], 1, "SOP §2.3."),
Q(15, "Identify the failed engine:", ["By sound", "On two indications before any action", "By the first officer only", "After landing"], 1, "Golden rule."),
Q(16, "Gear-down flight increases:", ["Ceiling", "Fuel burn and reduces ceiling and climb gradient", "Speed", "Range"], 1, "Use OM B gear-down data."),
Q(16, "A flapless landing means:", ["Lower speed", "Higher speed, longer roll and tail-strike risk", "Shorter distance", "No change"], 1, "Choose the longest runway."),
Q(17, "Crew oxygen is required at all times above a cabin altitude of:", ["10,000 ft", "13,000 ft", "15,000 ft", "25,000 ft"], 1, "OM A §8.8.1.1."),
Q(17, "First action in a rapid depressurisation:", ["Call ATC", "Masks on, 100 %, communication", "Start the descent", "PA to passengers"], 1, "Masks first."),
Q(18, "Hot brakes after an RTO, no fire:", ["Evacuate", "Keep passengers on board and call the fire services", "Taxi to the stand at once", "Open all doors"], 1, "Evacuation causes injuries."),
Q(18, "Who calls ABORT and EVACUATE?", ["The PF", "The captain", "The senior cabin crew", "ATC"], 1, "Captain's authority."),
Q(19, "Cabin fire not confirmed out:", ["Continue to destination", "Land immediately at the nearest suitable aerodrome", "Climb", "Wait 30 min"], 1, "Do not wait for a better aerodrome."),
Q(20, "Life jackets in a ditching are inflated:", ["Before impact", "Outside the aircraft", "During the approach", "Never"], 1, "Never inside the cabin."),
Q(21, "Unexpected mask drop with normal cabin altitude:", ["Emergency descent", "Reassure passengers and inform maintenance", "MAYDAY", "Divert"], 1, "Check the cabin altitude first."),
Q(22, "The NOTOC contains:", ["Passenger list", "Dangerous goods: class, UN number, quantity, hold position", "Fuel figures", "Crew list"], 1, "Kept on board."),
Q(22, "Under threat, the flight deck door:", ["Is opened to calm the situation", "Is never opened", "Is opened on cabin crew request", "Is unlocked"], 1, "Never open under threat."),
Q(23, "From the third sector, the duty limit is reduced by:", ["15 min per sector", "30 min per sector, up to 2 h", "1 h per sector", "Nothing"], 1, "OM A §7.2.2."),
Q(24, "The MEL:", ["Decides whether the aircraft is fit", "Does not relieve the commander of deciding the aircraft is fit", "Only applies to maintenance", "Can be ignored by the captain"], 1, "MEL §II."),
Q(25, "CEL speed tolerance without engine failure:", ["±5 kt", "±10 kt", "±15 kt", "±20 kt"], 0, "OM D §2.2.4.4.2.4."),
Q(25, "Target score for each PL knowledge check:", ["5/10", "7/10", "8/10", "10/10"], 2, "8/10."),
]

COURSE = dict(
    slug="captain-upgrade",
    title="Captain Upgrade — Command Course",
    header_title="Captain Upgrade",
    tagline="The Domestic Airlines command course of OM D §2.2 with the 20 practical briefings PL 01–PL 20: authority of the captain, manuals, leadership and TEM, fuel, weather, minima, mass and balance, performance, navigation, procedures, abnormal and emergency operations, security, flight time limits and the line release check.",
    purpose="Prepare company first officers for their first command following OM D §2.2 (specific training for captains) and the command upgrade syllabus (OM D §2.3.6), with every rule taken from OM A, OM B, OM C, the SOP and the MEL — aligned with ICAO Annex 6 Part I chapter 9 and EASA ORO.FC.205.",
    audience="Senior first officers selected for the command course on the Dash 8-Q200, Dash 8-Q400 and B737-800; TRIs and TREs for the line training briefings.",
    objectives=["Describe the command course and the line release check", "Exercise the captain's legal authority and responsibility", "Find and apply the rules of OM A, OM B, OM C, OM D, SOP and MEL",
                "Lead the crew with CRM/TEM and a structured decision method", "Prepare the flight: fuel, weather, minima, mass and balance, performance",
                "Manage the flight: navigation, procedures, go-around and diversion", "Manage abnormal and emergency situations as captain",
                "Apply security, dangerous goods and special flight rules", "Apply fitness and flight time limitations"],
    icon="people", cert_prefix="CPT", quiz_count=25, pass_mark=80,
    finale=None,
    modules=[dict(title="The Command Course and the Captain", summary="OM D §2.2, authority and responsibility, company manuals, leadership and TEM", icon="people", lessons=range(1, 5)),
             dict(title="Operational Framework", summary="PL 08 air traffic regulations", icon="search", lessons=range(5, 6)),
             dict(title="Flight Preparation", summary="PL 02 fuel, PL 03 weather, PL 04 minima, PL 06 mass and balance, PL 07 aerotechnics, PL 09 performance", icon="runway", lessons=range(6, 12)),
             dict(title="In-Flight Management", summary="PL 05 navigation, PL 10 procedures, PL 11 go-around and diversion", icon="plane", lessons=range(12, 15)),
             dict(title="Abnormal Operations", summary="PL 12 engine failure, PL 15–16 gear and flaps, PL 17 pressurisation", icon="gear", lessons=range(15, 18)),
             dict(title="Severe Emergencies, Security and Rescue", summary="PL 13 RTO and evacuation, PL 14 fire, PL 18 ditching, PL 19 equipment, PL 20 special flights", icon="drop", lessons=range(18, 23)),
             dict(title="Being in Command", summary="Fitness and flight time, what changes in command, the line release check and study plan", icon="people", lessons=range(23, 26))],
    lessons=LESSONS, questions=QUESTIONS,
    images={n: ("photo", t, t) for n, t in {
        1: "The command upgrade course", 2: "The command decision model", 3: "The captain's day", 4: "The command decision model",
        5: "Radio failure decision", 6: "Composition of the fuel load", 7: "Microburst", 8: "Decision point DA and MDA", 9: "Centre of gravity envelope",
        10: "Thrust required and available", 11: "Take-off flight path", 12: "Equal-time point and point of no return", 13: "Non-normal procedure sequence",
        14: "Hold or divert", 15: "Rejected take-off decision band", 16: "Flapless landing", 17: "Emergency descent profile", 18: "Evacuate or remain on board",
        19: "The command decision model", 20: "Ditching heading", 21: "Emergency descent: masks and crew actions", 22: "Unlawful interference priorities",
        23: "The captain's day", 24: "The captain's load sheet check", 25: "The command upgrade course"}.items()},
)
