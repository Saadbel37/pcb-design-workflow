# Power budget

Build a table per operating mode: `source → converter → rail → load | voltage range | current | duration/duty cycle | power | margin | evidence`. Separate sleep, normal operation, startup and simultaneous peaks. Leave unknown loads open rather than using zero.

1. Sum currents only on the same rail. Document which loads can coincide. Check peak current against the source, protection, connector, track and converter. Use average power for energy estimates, not for peak limits.
2. Work upstream from the loads. For DC use `P = V × I`. For a switching converter use `P_in = P_out / η` with efficiency supported at the operating point. Add internal consumption only if not already included. For a simple three-terminal linear regulator use `P_loss = (V_in − V_out) × I_out + V_in × I_GND`. Avoid double-counting losses.
3. Check load voltage after forward and return drops (`ΔV = I × R`). Compare minimum input under load against output plus required headroom. Check losses separately at high input. For a capacitor `I = C × dV/dt`; without a ramp rate this does not establish inrush current.
4. At steady state, check that input power equals load power plus losses. Include stored energy changes during transients. Report the limiting path and smallest margin per mode.

Example ignoring internal current: `5 V × 0.1 A = 0.50 W` input, `3.3 V × 0.1 A = 0.33 W` load and `0.17 W` loss. This does not establish [thermal margin](keep-it-cool.md).
