---
type: Harness Rule
title: Safety-Critical Hardware Prototypes
description: Hazardous-energy separation, protection topology, strain relief, documentation, and expert review for hardware prototypes
tags: [harness-rules, hardware, safety, mains, prototype]
status: stable
generated:
  by: agent/devin
  at: 2026-12-26T00:00:00Z
sources:
  - id: esphome-emotion-control-ls-enclosure
    resource: /esphome-emotion-control-ls/hardware/enclosure-wip
    title: 230 V enclosure prototype with input protection and printed HV cover
---

# Safety-Critical Hardware Prototypes

Applies when a design can expose users or equipment to hazardous energy, including mains voltage, high current, stored energy, moving parts, heat, or high-pressure systems.

## Hazard model first

- Identify every energy domain and failure mode before arranging parts or writing firmware assumptions.
- Do not describe a prototype as safe, certified, double-insulated, flame-retardant, or compliant merely because individual parts or materials carry such claims.
- Mark unresolved measurements, ratings, and review steps as open risks rather than hiding them in implementation details.

## Separation and protection

- Physically separate hazardous-energy circuits from user-accessible and low-voltage circuits; add barriers or covers where accidental contact is plausible.
- Treat reversible mains conductors as potentially live. Do not rely on plug orientation unless the design uses a properly rated polarized connection system.
- Place protective devices so their expected failure modes are controlled by upstream protection. Verify voltage, current, breaking capacity, energy rating, and polarity requirements from the manufacturer data.
- Keep protective devices, terminals, and solder joints mechanically fixed and insulated; loose conductive parts are a defect even when the schematic is correct.

## Mechanical integration

- Provide strain relief appropriate to the measured cable, bend radius, and enclosure material.
- Use fastener systems intentionally: self-tapping threads, heat-set inserts, machine screws, clamps, or adhesive systems are distinct design choices with different reuse and pull-out behavior.
- Do not let unsupported boards, wires, shields, or antenna areas move into hazardous or high-temperature zones.

## Low-voltage interfaces

- Verify the required supply voltage and input tolerance of every module before connecting it to a regulator or supply rail.
- Keep RF antenna keep-outs and grounding constraints explicit when radio modules share an enclosure with power electronics.

## Documentation and review

- Maintain a rated parts list, wiring/schematic concept, assembly sequence, and open-risk list with the hardware design.
- Record which parts are fit-test-only and which are intended for energized use.
- Require review by a qualified person before energizing a hazardous prototype when the work is not already inside a certified product or professionally controlled process.

## Boundary

Project-specific dimensions, part numbers, regulatory interpretations, enclosure geometry, and validation commands belong in the consumer project. This rule defines only the portable safety posture.
