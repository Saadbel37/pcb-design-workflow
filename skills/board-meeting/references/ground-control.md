# Forward and return current paths

Mark each critical path on the schematic and actual stack-up: `source | load | forward path | return | reference layer | transition | bottleneck`. Consider DC, fast edges and switching states separately. A shared net name does not prove a short return path.

1. Close the loop back to the source. For fast load changes, identify the local loop through the decoupling capacitor and ground pin. For converters compare both switching states and focus on the changing current path.
2. For DC, check common resistance and reference shifts (`I × R`). For fast edges, consider loop area and shared inductance (`L × dI/dt`), not just clock frequency. Mark slots, cutouts, narrow copper bridges and interruptions from via fields.
3. Trace the return at each layer change. For the same reference potential, check for nearby return vias. For different references, determine the allowed AC path and required decoupling. Preserve isolation barriers; never bridge grounds as a generic fix.

Record net, layer, coordinates, affected function and one concrete correction. Recheck after zone refill. Without stack-up or copper data, report only a hypothesis to verify.
