---
type: Harness Rule
title: Agentic CAD and Print Validation
description: Parametric source-of-truth models, strict geometry validation, assembly clearances, print orientation, reproducible exports, and fit-test discipline
tags: [harness-rules, cad, 3d-printing, validation, hardware]
status: stable
generated:
  by: agent/devin
  at: 2026-12-26T00:00:00Z
sources:
  - id: esphome-emotion-control-ls-enclosure
    resource: /esphome-emotion-control-ls/hardware/enclosure-wip/model/enclosure.sculta
    title: Parametric enclosure with strict watertight validation and printable part exports
---

# Agentic CAD and Print Validation

Applies when agents create or modify mechanical CAD, printable geometry, enclosures, brackets, fixtures, or multi-part assemblies.

## Source of truth

- Keep a parametric source model as the source of truth; generated STL/3MF/STEP/OBJ files are artifacts, not editable masters.
- Name dimensions and tolerances after the physical meaning they represent. Do not hide critical assumptions in unexplained constants.
- Treat unmeasured dimensions as assumptions and expose them in documentation or parameters.

## Strict geometry validation

- Validate models with the strictest available geometric checks before export: watertightness, non-manifold edges, boundary edges, unexpected disconnected shells, self-intersection, and units.
- Validate assembly state separately from print layout. Assembly correctness does not imply printability.
- Check collisions and minimum clearances with representative part envelopes, not only visual inspection.

## Print orientation and manufacturability

- Place every exported printable part in its intended print orientation and verify its build-plane contact and bounding box.
- Check combined print plates against the target bed size; provide individual exports when a plate is too large or when materials/colors differ.
- Make layer-sensitive features explicit: small holes, screw recesses, unsupported spans, thin ribs, embossed text, hinges, clips, and horizontal holes.
- Declare the fastener concept and material assumptions rather than leaving them implicit.

## Reproducible outputs

- Regenerate exports, drawings, previews, and placement diagrams from the same source revision.
- Inspect exported artifacts after generation; do not assume export preserves the validated source geometry.
- Record the validation command or procedure in the project so the result can be reproduced.

## Fit-test discipline

- Prefer a small critical-feature test print before committing expensive material or long print time when dimensions are uncertain.
- Distinguish fit-test prototypes from parts intended for functional, load-bearing, or hazardous-energy use.
- Update the model from measured real parts instead of accumulating compensating offsets.

## Boundary

Tool-specific commands, printer profiles, material names, project dimensions, and export scripts belong in the consumer project. This rule defines portable validation expectations.
