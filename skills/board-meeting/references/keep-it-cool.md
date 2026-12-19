# Thermal margin

Record dissipation by operating mode, local ambient temperature, package, copper area and thickness, stack-up, thermal vias, mounting, airflow and nearby heat sources. Use the part's dissipation, not power delivered to the load.

1. Compare the actual assembly with the manufacturer's test board and conditions. `RθJA` depends on the board and environment. For a suitable steady-state approximation use `T_j ≈ T_a + P_loss × RθJA`. State model limits and uncertainty. Treat a different board as a scenario only.
2. For `P_loss > 0`, derive the required upper bound `RθJA ≤ (T_j,target − T_a,max) / P_loss`. Set the target from operating limits, derating and required margin, not shutdown temperature. If the target is below ambient, passive cooling to ambient alone cannot meet it.
3. Assess pulses using appropriate transient thermal impedance, duration, repetition rate and starting temperature. Do not substitute `RθJC` or a characterization parameter for `RθJA`. Surface temperature is not necessarily junction temperature.

Report `case | loss | setup/source | temperature range | target | margin | remaining validation`. Without a defensible thermal path, report the required bound and missing evidence. For sensors also assess measurement error from self-heating.
