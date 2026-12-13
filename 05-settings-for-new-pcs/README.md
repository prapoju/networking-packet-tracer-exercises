# Scenario
<p align="center">
  <img src="../diagrams/05-settings-for-new-pcs/office-today.svg" width="620" alt="Deployment diagram: R1 (1941) with G0/0 at IP 192.168.20.1, mask 255.255.255.0; S (Server-PT) at IP 192.168.20.2, mask 255.255.255.0, gateway 192.168.20.1; A (PC-PT) with no settings; all of them connected to Switch 1 (2960) with factory settings; B (PC-PT) with no settings, not connected yet">
  <br><em>The office today.</em>
</p>

# The problem

Arrange the network so that:

* A gets its IP address, mask and gateway without anyone typing them on A.
* A can reach S and R1.
* When B is plugged into Switch 1, it gets its settings the same way, and nothing else in the network has to change.

# Constraints

* Never type an IP address, mask or gateway on A or B.
* R1 and S keep the settings in the diagram.
* Addresses from 192.168.20.1 to 192.168.20.99 are kept for devices with fixed settings, like R1 and S. No PC may get one.
* PCs get addresses from 192.168.20.100 to 192.168.20.199.
* Use a `1941` for R1, a `2960` for Switch 1, a `Server-PT` for S and `PC-PT` for the PCs.

# Deliverables

* `solution/pkt/solution.pkt`, your Packet Tracer file.
* `solution/README.md`. This structure is only a suggestion:
  * **A) Experiments:** each test you ran in Packet Tracer. What you set up, what you did (for example, a ping from A to S), and what happened, with a screenshot.
  * **B) Reasoning and conclusions:** what you concluded from each experiment and why. Include the conclusions that turned out wrong, and what proved them wrong.
  * **C) Solution:** the final network. Each decision you made (a setting, a cable, a device) and why, plus explanations of the behaviors you saw in Packet Tracer.
  * **D) Theoretical questions:** questions about concepts you learned while solving the problem and consider important, with your answers. For example: "What is a DHCP lease?"
  * **E) Problem-solving questions:** questions about hypothetical scenarios that change part of the problem, with your answers. For example: "If S were turned off, could B still get its settings?"

