---
name: fab-ready
description: Prepare or verify PCB fabrication and assembly exports, Gerbers, drills, BOM and pick-and-place data.
---

# Manufacturing records · 07

Default to English. If the user writes in another language, reply in that language.

Read [review and resume](../board-meeting/review.md) and [manufacturing](../pcb-design-workflow/Praxis.md#manufacturing) first. Identify the reviewed design, variant, fabricator requirements, output format and pending reviews. If prerequisites are missing, deliver only a gap list or a clearly labeled draft.

Choose one task:

- **Prepare a package:** Use a new subfolder in `07_Fertigung`. Record output job, tool version, date, revision, variant, scope, filenames, checksums and exceptions. Check completeness against the agreed file list. Exclude obsolete exports.
- **Check fabrication data:** Open the actual exports in an independent viewer. Compare stack-up, scale, outline, cutouts, masks, copper, plated and non-plated holes against requirements. Document any viewer or format limitations.
- **Check assembly data:** Match each fitted reference exactly once across BOM, position file and drawing. Separate DNP and manual assembly. Verify units, origin, bottom-side mirroring, rotation, pin 1 and polarity using asymmetric parts in the preview.

Deliver the manifest or report with deviations and affected files. Recheck changed exports. **STOP** at the result. Preparation, technical review, release, sending, ordering and assembly are separate actions.
