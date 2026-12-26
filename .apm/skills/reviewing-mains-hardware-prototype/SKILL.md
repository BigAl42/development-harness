---
name: reviewing-mains-hardware-prototype
description: Review hazardous-energy hardware before ordering, wiring, or energizing. Use for AC input, power supplies, fuses, MOVs, cable entries, or mixed-voltage electronics.
user-invocable: true
---

# Reviewing Mains Hardware Prototypes

Use this skill for document/design review of hardware that may contain mains voltage or other hazardous energy. Do not use it to justify unsafe energization.

## When to use

- The design includes AC input, power-supply modules, relays, heaters, motors, high current, stored energy, or user-accessible wiring.
- The user asks for a parts list, wiring review, enclosure review, or readiness assessment.

## Inputs to collect

1. Plug/inlet/cable concept and whether conductor polarity is reversible.
2. Power-supply datasheet or recommended input-protection circuit.
3. Proposed fuse, MOV/TVS, capacitor, choke, cable, gland, switch, and terminal ratings.
4. Mechanical layout, enclosure material, separation barriers, wire routes, and fastening concept.
5. All low-voltage module supply requirements and antenna keep-outs.

## Procedure

### 1. Establish the hazard boundary

- List hazardous-energy nets, stored-energy points, hot surfaces, and user-touchable parts.
- Separate "unpowered fit prototype" from "energized prototype" explicitly.
- Stop and escalate if the user expects certification, compliance, or guaranteed safety.

### 2. Review input and protection topology

- Check whether the plug/inlet can reverse phase and neutral.
- If polarity is reversible, require a topology that does not depend on identifying phase; document both conductors as potentially live.
- Verify fuse voltage, current, time characteristic, and breaking capacity against the supply and power supply inrush.
- Verify MOV/TVS continuous voltage, surge rating, placement after upstream protection, and failure behavior.
- Check optional X/Y capacitors and common-mode chokes only when the layout actually reserves safe space for them.

### 3. Review mechanical containment

- Confirm the cable entry has strain relief matched to the measured cable diameter.
- Check that hazardous solder joints and terminals are insulated and mechanically fixed.
- Check separation barriers, covers, screw posts, wire channels, and board retention for loosening or incorrect assembly.
- Identify sharp print edges, unsupported wires, or parts that can migrate into hazardous areas.

### 4. Review low-voltage integration

- Verify every module supply voltage independently; never power a 3.3 V radio/module directly from a 5 V rail.
- Confirm regulator capacity, ground routing, antenna keep-out, and isolation between high- and low-voltage wiring.

### 5. Review documentation completeness

Require, before build:

- rated BOM with example manufacturer part numbers where possible
- current wiring/schematic concept
- placement and assembly diagram
- enclosure/material limitations
- open measurements and assumptions
- qualified-review gate before first energization

### 6. Report outcome

Use one of these verdicts:

- **Documentation review passed** — design documents are internally consistent, but still not certified
- **Changes required** — list blocking corrections before ordering or assembly
- **Escalate** — uncertainty requires an electrician, engineer, measured datasheet, or certification expert

Include exact corrections and missing measurements. Do not end with generic "be careful" advice.

## Never do

- Never instruct the user to work on live mains parts.
- Never treat continuity or visual inspection as sufficient safety validation.
- Never claim a printed enclosure is certified because it uses flame-retardant filament.
