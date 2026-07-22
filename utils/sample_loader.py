"""
Built-in sample industrial documents for demo purposes.
These simulate real industrial facility documents: maintenance SOPs, safety procedures,
equipment manuals, and regulatory references.
"""

def load_sample_docs() -> dict:
    """Return a dict of {filename: text_content} with realistic industrial documents."""

    docs = {}

    # ── Doc 1: Centrifugal Pump Maintenance SOP ──────────────────────────────
    docs["Centrifugal_Pump_Maintenance_SOP_P101.txt"] = """
STANDARD OPERATING PROCEDURE
Document No: MAINT-SOP-001
Equipment: Centrifugal Pump P-101 (Cooling Water Circuit)
Revision: 4 | Date: January 2024

1. SCOPE
This procedure covers routine maintenance, inspection, and overhaul of Centrifugal Pump P-101
located in the Cooling Water Circuit, Building 3, Unit 2.

2. EQUIPMENT SPECIFICATIONS
- Equipment Tag: P-101
- Type: Horizontal Centrifugal Pump
- Manufacturer: KSB Pumps Ltd
- Model: Etanorm 065-040-250
- Rated Flow: 120 m³/hr
- Rated Head: 45 metres
- Motor Power: 22 kW, 415V, 50Hz
- Speed: 1450 RPM
- Fluid: Cooling Water (pH 7.0-8.5)
- Operating Temperature: 25-45°C
- Bearing Type: Deep groove ball bearings (Drive End: 6310, Non-Drive End: 6308)

3. MAINTENANCE SCHEDULE
3.1 Daily Checks (Operator)
- Check pump for unusual noise or vibration
- Verify seal water flow to mechanical seal (min 2 LPM)
- Check bearing temperature (max 70°C above ambient)
- Check coupling alignment visually
- Record operating pressure and flow in shift log

3.2 Weekly Preventive Maintenance (Technician)
- Lubricate bearings with Mobil Grease XHP 222 (3-5 strokes per grease nipple)
- Check and tighten gland packing if applicable
- Inspect mechanical seal for leakage (max 10 drops/min acceptable)
- Check base plate bolts for tightness
- Clean strainer upstream of pump suction

3.3 Monthly Maintenance
- Vibration measurement (baseline: 2.8 mm/s RMS, alarm: 7.1 mm/s, trip: 11.2 mm/s)
- Check coupling condition and alignment (max offset: 0.05 mm)
- Inspect impeller for wear and cavitation damage
- Check motor insulation resistance (min 1 MΩ)
- Test automatic standby pump start function

3.4 Annual Overhaul
- Complete disassembly and inspection
- Replace mechanical seal assembly
- Replace bearings if vibration or temperature exceed limits
- Measure impeller wear ring clearance (replace if > 0.5 mm)
- Clean and inspect volute casing
- Performance test after reassembly

4. LOCKOUT/TAGOUT PROCEDURE
MANDATORY: Before any maintenance, follow LOTO-001:
Step 1: Notify control room operator, get clearance
Step 2: Stop pump using local panel switch
Step 3: Isolate electrical supply at MCC panel — lock with personal padlock
Step 4: Close suction valve V-101 and discharge valve V-102 — lock both
Step 5: Open vent valve V-103 to depressurise casing
Step 6: Verify zero energy state — test start button confirms no response
Step 7: Attach DANGER tag signed by technician and supervisor

5. SPARE PARTS
Critical spares maintained in store:
- Mechanical seal set (Part No: KSB-7834-MS) — Min stock: 2
- Bearing set (6310 + 6308) — Min stock: 2 sets
- Impeller (Part No: KSB-7834-IMP) — Min stock: 1
- Gasket set — Min stock: 3

6. SAFETY PRECAUTIONS
- Always wear PPE: Safety shoes, gloves, safety glasses minimum
- If working on chemical service pump: add chemical resistant gloves and face shield
- Never run pump dry — damage occurs within 30 seconds
- Do not operate below minimum flow (30 m³/hr) — risk of cavitation
- Hot work permit required if welding near pump (within 5 metres)

7. RECORD KEEPING
All maintenance activities to be recorded in SAP PM Work Order.
Vibration and temperature trends tracked in CMMS system.
Annual overhaul report to be submitted to Asset Integrity department.
"""

    # ── Doc 2: Confined Space Entry Procedure ────────────────────────────────
    docs["Confined_Space_Entry_Procedure_HSE-002.txt"] = """
HEALTH, SAFETY & ENVIRONMENT PROCEDURE
Document No: HSE-SOP-002
Subject: Confined Space Entry
Revision: 6 | Date: March 2024
Applicable Standard: Factory Act 1948 Section 36 | OISD-STD-105

1. PURPOSE
To establish safe procedures for entry into confined spaces to prevent injury, illness,
or death from hazardous atmospheres, engulfment, entrapment, or other hazards.

2. DEFINITIONS
Confined Space: Any space that:
(a) Is large enough to enter and perform work
(b) Has limited means of entry or exit
(c) Is not designed for continuous human occupancy

Permit-Required Confined Space (PRCS): A confined space with one or more of:
- Hazardous atmosphere (flammable, toxic, or oxygen-deficient)
- Material that could engulf entrant
- Internal configuration that could trap/asphyxiate entrant
- Any other serious safety or health hazard

Examples at this facility:
- Reactor vessels V-201, V-202, V-203
- Underground drainage sumps S-01 to S-12
- Boiler drums BD-01, BD-02
- Storage tanks TK-101 to TK-108
- All drains larger than 600mm diameter

3. RESPONSIBLE PERSONNEL
Entry Supervisor: Person responsible for determining conditions, authorising entry, overseeing entry operations. Must be a certified Confined Space Supervisor.
Attendant: Stationed outside at all times during entry. Cannot leave post.
Entrant: Person entering the confined space. Must be medically fit.
Rescue Team: Fire & Safety department, available within 5 minutes.

4. PRE-ENTRY REQUIREMENTS
4.1 Permit Issuance
- Confined Space Entry Permit (Form HSE-CS-01) to be issued by HSE Officer
- Permit valid for maximum 8 hours (one shift)
- New permit required for each entry or if conditions change
- Permit must be posted at entry point during operations

4.2 Atmospheric Testing (MANDATORY)
All tests by calibrated multi-gas detector. Record readings on permit.
- Oxygen: Must be 19.5% to 23.5% (action level: < 19.5% or > 23.5%)
- Flammable gases (LEL): Must be < 10% LEL before entry, < 25% during work
- Carbon Monoxide: Must be < 25 ppm (TWA), < 100 ppm (STEL)
- Hydrogen Sulfide: Must be < 1 ppm before entry (IDLH: 50 ppm)
- Test at top, middle, and bottom levels of space
- Continuous monitoring required during entry

4.3 Isolation and Purging
- All lines connected to confined space must be physically isolated (blanked/blinded)
- Isolation register to be completed
- Space to be purged with clean air — NOT nitrogen (creates asphyxiation risk)
- Minimum 10 air changes before testing

4.4 Personal Protective Equipment
Minimum PPE for all confined space entry:
- Full face positive pressure SCBA (if atmosphere not verified safe)
- Chemical resistant coveralls
- Safety helmet with chin strap
- Safety shoes
- Intrinsically safe torch
- Communication device
- Rescue harness with lifeline

5. DURING ENTRY
- Attendant must maintain continuous communication with entrant every 5 minutes
- Continuous gas monitoring — evacuate immediately if alarm sounds
- No more than 2 entrants in confined space at one time
- Rest breaks outside the space every 45 minutes
- Hot work strictly prohibited inside confined space unless separate Hot Work Permit issued

6. EMERGENCY PROCEDURES
If entrant becomes unresponsive or alarm activates:
Step 1: Attendant DOES NOT ENTER — activates emergency alarm
Step 2: Call Fire & Safety: Extension 2222 / Radio Channel 3
Step 3: Rescue team enters with SCBA and rescue equipment
Step 4: DO NOT attempt non-permit rescue — most fatalities are would-be rescuers
Step 5: First aid to be administered at safe location outside space
Step 6: Notify HSE Manager and Plant Manager immediately

7. POST-ENTRY
- Entry supervisor cancels permit and posts "ENTRY COMPLETE"
- All isolation points reinstated as per isolation register
- Confined space secured against unauthorised re-entry
- All permits filed in HSE records for minimum 5 years

8. TRAINING REQUIREMENTS
- All entrants, attendants, and supervisors: Annual confined space training
- Rescue team: Bi-annual practical rescue drill
- Gas detector operation: Annual competency assessment
"""

    # ── Doc 3: Boiler Safety Manual ──────────────────────────────────────────
    docs["Boiler_Safety_Manual_BD01_BD02.txt"] = """
BOILER SAFETY OPERATING MANUAL
Document No: OPS-MAN-003
Equipment: Package Boilers BD-01 and BD-02
Revision: 3 | Date: November 2023
Applicable Regulation: Indian Boiler Regulation (IBR) 1950 | Factory Act 1948

1. BOILER SPECIFICATIONS
Boiler BD-01:
- Type: Fire Tube Package Boiler
- Capacity: 5 TPH (steam generation)
- Working Pressure: 10.5 kg/cm² (gauge)
- Design Pressure: 12.0 kg/cm²
- Steam Temperature: 184°C (saturated)
- Fuel: Natural Gas (GCV: 8500 kcal/Nm³)
- IBR Certificate No: IBR-MH-2019-4521

Boiler BD-02: Identical specifications to BD-01

2. SAFETY DEVICES (MANDATORY — DO NOT BYPASS)
2.1 Safety Valves
- Two spring-loaded safety valves per boiler (IBR requirement)
- Set Pressure: 11.5 kg/cm² (first lifting), 11.8 kg/cm² (second)
- Test frequency: Monthly — Easing gear test, Annual — Popping test
- Annual IBR inspection certificate required

2.2 Low Water Level Protection
- Electrode type level controller — low-level alarm at 50%, trip at 25% of gauge glass
- Tri-electrode low-water cut-off — automatic burner shutdown
- Gauge glass to be blown down daily (both before starting)
- Never bypass low water trip under any circumstances

2.3 High Pressure Trip
- Pressure controller: alarm at 10.8 kg/cm², shutdown at 11.0 kg/cm²
- Bourdon tube pressure gauge — test monthly with deadweight tester

2.4 Flame Failure Protection
- UV scanner — burner shutdown within 2 seconds of flame failure
- Test monthly — simulate flame failure and verify automatic shutdown

3. STARTUP PROCEDURE
Pre-startup Checks (complete Boiler Pre-Start Checklist Form OPS-CL-003):
□ Water level visible in both gauge glasses (50-75% normal operating level)
□ All drain and blowdown valves CLOSED
□ Steam outlet valve CLOSED
□ Gas supply pressure correct (180-220 mbar)
□ All safety valves and interlocks functional (test before first start each shift)
□ Combustion air fan operating
□ No maintenance work in progress — check permit board
□ IBR certificate current and displayed

Startup Sequence:
1. Open gas pilot valve — verify pilot flame established within 10 seconds
2. Open main gas valve — verify main flame established
3. Monitor furnace pressure, steam pressure, and water level continuously
4. Raise steam pressure at maximum 1 kg/cm²/minute to prevent thermal shock
5. Open steam outlet valve slowly when pressure reaches 8 kg/cm²
6. Notify steam consumers and control room that boiler is online

4. EMERGENCY PROCEDURES
4.1 Low Water Emergency
IMMEDIATE ACTION: Shut down boiler at MCC panel
DO NOT ADD COLD WATER TO HOT BOILER — risk of explosion
Allow to cool naturally — minimum 4 hours before inspection
Inspect tubes for overheating, bowing, or scale formation
Report to Plant Manager and Boiler Inspector before restarting

4.2 High Pressure Emergency
Reduce fuel input immediately — reduce firing rate
Open startup vent to release pressure
If pressure exceeds safety valve set point, verify safety valves lifting
If safety valves fail to lift: EVACUATE AREA — alert fire team
Do not attempt to manually reduce pressure by opening safety valve by hand

4.3 Gas Leak Emergency
Stop boiler immediately
Close gas isolation valve (FCV-101 at battery limit)
Evacuate building — activate gas alarm
No electrical switching in leak area (spark ignition risk)
Call fire team: Extension 2222
Do not re-enter until gas team gives all-clear

5. STATUTORY REQUIREMENTS
- IBR inspection: Annual by competent person (boiler inspector)
- Hydraulic test: Every 4 years to 1.5 times working pressure
- Safety valve test: Annual (certified boiler inspector witnessing)
- Feed water quality: pH 8.5-9.5, TDS < 2000 ppm, hardness < 5 ppm
- Log book maintenance: Mandatory — entries every 4 hours by operator
- Boiler attendant: Must hold valid IBR Boiler Attendant Certificate

6. BLOWDOWN PROCEDURES
6.1 Bottom Blowdown (Daily)
Purpose: Remove settled sludge and maintain TDS
Frequency: Once per shift (3 times daily)
Duration: 3-5 seconds per blowdown valve, maximum 30 seconds total
Caution: Ensure adequate water level before and during blowdown
Record all blowdowns in boiler log book

6.2 Continuous Surface Blowdown
- Automatic — controlled by TDS controller
- Verify TDS controller calibration monthly
- Blowdown to heat recovery unit, not direct to drain
"""

    # ── Doc 4: OISD/Factory Act Regulatory Reference ─────────────────────────
    docs["Regulatory_Reference_OISD_FactoryAct.txt"] = """
REGULATORY REFERENCE DOCUMENT
Document No: REG-REF-004
Subject: Key Requirements — Factory Act 1948 & OISD Standards
Revision: 2 | Date: February 2024
Maintained by: HSE Department

=== FACTORY ACT 1948 — KEY SAFETY PROVISIONS ===

Section 21 — Fencing of Machinery
All dangerous parts of any machinery in motion must be securely fenced.
Fixed guard required for all rotating machinery accessible to workers.
Inspection of guards: Monthly by Safety Officer.

Section 22 — Work on or near Machinery in Motion
Work on machinery in motion only by trained and authorised persons.
Tight-fitting clothing mandatory when working near rotating equipment.
Women and young persons (under 18): Prohibited from working near unguarded machinery.

Section 28 — Hoists and Lifts
Statutory examination: Every 6 months by Competent Person.
Safe Working Load (SWL) to be marked and never exceeded.
Operations log to be maintained.

Section 29 — Lifting Machines, Chains, Ropes and Lifting Tackle
Examination by Competent Person: Every 12 months minimum.
Defective equipment to be taken out of service immediately.
Records maintained for minimum 5 years.

Section 36 — Precautions against Dangerous Fumes and Gases
No person shall enter any confined space where dangerous fumes may be present
unless they carry suitable breathing apparatus.
Standby person must be present at all times during entry.
Rescue equipment to be immediately available.
Atmospheric testing mandatory before entry.

Section 37 — Explosive or Inflammable Dust, Gas, etc.
All practicable measures to prevent accumulation of explosive or flammable dust/gas.
Electrical fittings in hazardous areas: Flameproof or intrinsically safe (IS) type.
No open flames or unprotected electrical equipment in classified hazardous areas.

Section 38 — Precautions in Case of Fire
Fire exits — sufficient in number, unobstructed, clearly marked.
Fire alarm system — automatic detection, audible throughout facility.
Fire fighting equipment — maintained and inspected annually.
Fire drill — at least once every 6 months.

Section 41B — Disclosure of Information on Hazardous Processes
Occupier to disclose information on hazards to workers, Chief Inspector, Local Authority.
Safety Committee to include workers' representatives.
Emergency plan to be submitted to District Collector.

=== OISD-STD-105: WORK PERMIT SYSTEM ===

This standard applies to all oil industry installations and is widely adopted in Indian industry.

Permit Types Required:
1. Hot Work Permit — Any work creating ignition source (welding, grinding, drilling)
2. Cold Work Permit — Non-ignition work in hazardous areas
3. Confined Space Entry Permit — All confined space entries
4. Electrical Isolation Permit — Isolation of electrical equipment
5. Line Breaking Permit — Opening of process piping or equipment containing hazardous material
6. Work at Height Permit — Work at or above 2 metres

Permit Requirements (All Types):
- Issuing Authority: Plant/Area in-charge (minimum Shift Supervisor grade)
- Receiving Authority: Maintenance supervisor
- Safety Department: Must countersign all Hot Work and Confined Space permits
- Duration: Maximum one shift (8 hours). New permit for each shift.
- Display: Must be displayed at work site
- Cancellation: Issuing authority signs on completion or if conditions change

Gas Testing Requirements (OISD-105):
Before any Hot Work Permit:
- LEL < 10% (must be < 1% for hot work inside vessels)
- Oxygen 19.5-23.5%
- Toxic gases below TLV-TWA
- Gas testing by certified gas tester
- Continuous monitoring for work > 30 minutes

=== OISD-GDN-169: SAFETY MANAGEMENT SYSTEM ===

Key Elements Required:
1. Safety Policy — Signed by Chief Executive, communicated to all employees
2. Hazard Identification and Risk Assessment (HIRA) — For all operations, reviewed annually
3. Management of Change (MOC) — Formal procedure for any change to process/equipment
4. Incident Investigation — All incidents investigated within 48 hours, root cause analysis
5. Safety Audit — Annual internal audit, external audit every 3 years
6. Emergency Response Plan — Updated annually, mock drill twice yearly
7. Contractor Safety Management — HSE induction mandatory for all contractors
8. Permit to Work — Per OISD-STD-105 requirements
9. Training Matrix — All personnel trained per job requirements, records maintained

Performance Indicators to Track:
- Lost Time Injury Frequency Rate (LTIFR): Target < 0.5 per million man-hours
- Total Recordable Injury Rate (TRIR): Track monthly
- Near Miss Reporting Rate: Track monthly (high reporting = good safety culture)
- Safety Observation Card (SOC) rate: Minimum 1 per employee per month
- HSE Audit Non-Conformance closure rate: > 90% within due date

=== PESO: PRESSURE VESSEL INSPECTION REQUIREMENTS ===

All pressure vessels registered under Static and Mobile Pressure Vessels (Unfired) Rules 1981.

Inspection Frequency:
- Annual internal inspection by Inspecting Authority
- External inspection quarterly by Plant Engineer
- Hydraulic pressure test: Every 4 years at 1.5 times MAWP
- Ultrasonic thickness measurement: Annual (critical areas)
- Safety valve testing: Annual by licensed inspector

Documentation Required:
- Certificate of Registration
- Annual inspection certificate
- Thickness measurement records (retain for vessel life)
- Pressure test certificate
- Repair records

=== CHEMICAL HAZARDS — MATERIAL SAFETY DATA SHEETS ===

Hydrogen Sulfide (H2S):
- TLV-TWA: 1 ppm
- TLV-STEL: 5 ppm
- IDLH: 50 ppm
- Properties: Colourless, rotten egg smell (WARNING: smell fatigue above 100 ppm)
- PPE: Full face SCBA in areas where H2S may exceed TLV
- First Aid: Remove to fresh air, artificial respiration if not breathing, oxygen therapy
- Detector: Personal H2S detector mandatory in all areas with potential H2S

Ammonia (NH3):
- TLV-TWA: 25 ppm
- TLV-STEL: 35 ppm
- IDLH: 300 ppm
- PPE: Positive pressure SCBA, chemical splash goggles, acid-resistant gloves
- Detector: Fixed and portable ammonia detectors in refrigeration areas
"""

    # ── Doc 5: Electrical Safety Procedure ──────────────────────────────────
    docs["Electrical_Safety_LOTO_Procedure_HSE-005.txt"] = """
ELECTRICAL SAFETY AND LOCKOUT/TAGOUT PROCEDURE
Document No: HSE-SOP-005
Subject: Electrical Isolation and Lockout/Tagout (LOTO)
Revision: 5 | Date: December 2023
Standard: IS 5216, OISD-STD-137, Factory Act 1948 Section 22

1. PURPOSE
To prevent injury or death from unexpected energisation, startup, or release of stored energy
during maintenance or servicing of equipment.

2. SCOPE
This procedure applies to ALL maintenance work on electrical equipment including:
- Motors, switchboards, MCCs (Motor Control Centers)
- Transformers and bus bars
- Control panels and instrumentation
- Lighting systems
- UPS and battery rooms
- Any equipment with stored energy (hydraulic, pneumatic, thermal, gravitational)

3. AUTHORISED PERSONS
- Isolation can only be performed by: Authorised Electrician (Grade B or above)
- Verification of isolation: Two-person verification mandatory for 11kV and above
- Emergency isolation: Any trained operator can isolate under emergency using main switch
- Permit issuance: Electrical Engineer or above

4. LOCKOUT/TAGOUT EQUIPMENT
Each authorised employee must have:
- Personal safety padlock (uniquely keyed — NO master key)
- Safety tags (DANGER — DO NOT OPERATE)
- Lockout hasp (for multiple workers on same isolation point)
- Voltage tester (calibrated — test on known live source first)

5. LOTO PROCEDURE — STEP BY STEP

Pre-Isolation:
Step 1: Identify ALL energy sources: electrical, hydraulic, pneumatic, thermal, gravitational
Step 2: Notify affected personnel and control room operator
Step 3: Raise Electrical Isolation Permit (Form ELEC-01) — countersigned by area supervisor

Isolation:
Step 4: Switch off equipment from local push-button/control panel
Step 5: Disconnect at main isolation point (circuit breaker, isolator, or fuse)
Step 6: Lock isolation device with PERSONAL padlock
Step 7: Attach DANGER tag: "DANGER — DO NOT OPERATE — Locked out by [Name] — [Date/Time]"

Verification (CRITICAL — NEVER SKIP):
Step 8: Test voltage at equipment terminals with calibrated tester
Step 9: Attempt to START equipment from control panel — confirm no response
Step 10: Check all stored energy released: vent pneumatics, block/bleed hydraulics, restrain gravity loads

Work Commencement:
Step 11: All workers add personal padlocks to hasp before entering work area
Step 12: Begin work only after all workers have applied their locks

Restoration:
Step 13: Ensure all workers have removed their personal locks (each worker removes own lock)
Step 14: Check all tools, materials, and workers are clear
Step 15: Remove DANGER tag — Isolation permit cancelled by issuing authority
Step 16: Restore isolation device to service position
Step 17: Notify control room: "Equipment [tag] restored to service"

6. SPECIAL SITUATIONS
6.1 Multiple Workers
- Each worker must apply their OWN personal padlock to the hasp
- Minimum 2 locks on hasp when 2+ workers on same job
- Supervisor applies last lock, removes last lock
- Work CANNOT commence until all workers have applied their locks

6.2 Shift Handover During Work
- Outgoing shift supervisor: Do NOT remove lock until incoming supervisor's lock applied
- Incoming shift supervisor: Apply lock BEFORE outgoing supervisor removes lock
- Document handover in isolation permit log

6.3 11kV and Above Systems
- Written authority from Electrical Manager required
- Two-person verification of isolation mandatory
- Earthing and short-circuit device must be applied
- Minimum approach distance: 11kV systems — 0.9 metres

7. PROHIBITED ACTIONS
NEVER:
- Use another person's padlock or key
- Remove another person's lock without their knowledge (emergency exception below)
- Bypass or defeat any safety interlock
- Work on live electrical equipment unless specifically permitted (written hot work on live systems)
- Use damaged or uncalibrated voltage testers

8. EMERGENCY REMOVAL OF LOCK
If employee is absent and equipment must be urgently restored:
- Written authorisation from Plant Manager required
- HSE Manager to be notified
- Employee to be notified before returning to work
- Full investigation to be completed
- All actions documented in isolation register

9. TRAINING REQUIREMENTS
- LOTO Authorised Person: Initial training + annual refresher
- Affected employee: Awareness training — annual
- Practical demonstration required in initial certification
- Records: Training records maintained minimum 5 years

10. INSPECTION AND AUDIT
- Quarterly audit of LOTO compliance by HSE Department
- Annual review of procedure by Electrical Engineer
- Any LOTO-related near miss or incident: immediate procedure review
"""

    return docs



