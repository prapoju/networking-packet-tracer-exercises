# Scenario

A small network, 192.168.30.0/24, has two PCs and a server, all connected to one switch. Today, A and B only know each other by IP address.

<p align="center">
  <img src="../diagrams/06-names-instead-of-addresses/office-today.svg" width="520" alt="Deployment diagram: A (PC-PT) at IP 192.168.30.10, mask 255.255.255.0; B (PC-PT) at IP 192.168.30.20, mask 255.255.255.0; S (Server-PT) at IP 192.168.30.2, mask 255.255.255.0; all three connected to Switch 1 (2960) with factory settings">
  <br><em>The network today.</em>
</p>

# The problem

Arrange the network so that:

* A can reach B using the name `b.example.com` instead of B's IP address.
* B can reach A using the name `a.example.com` instead of A's IP address.

# Constraints

* A, B and S keep the IP addresses and masks in the diagram.
* Use `PC-PT` for A and B, a `Server-PT` for S and a `2960` for Switch 1.

# Deliverables

* `solution/pkt/solution.pkt`, your Packet Tracer file.
* `solution/README.md`. This structure is only a suggestion:
  * **A) Experiments:** each test you ran in Packet Tracer. What you set up, what you did (for example, a ping from A to `b.example.com`), and what happened, with a screenshot.
  * **B) Reasoning and conclusions:** what you concluded from each experiment and why. Include the conclusions that turned out wrong, and what proved them wrong.
  * **C) Solution:** the final network. Each decision you made (a setting, a cable, a device) and why, plus explanations of the behaviors you saw in Packet Tracer.
  * **D) Theoretical questions:** questions about concepts you learned while solving the problem and consider important, with your answers. For example: "What is a DNS record?"
  * **E) Problem-solving questions:** questions about hypothetical scenarios that change part of the problem, with your answers. For example: "If S were turned off, could A still reach B by its IP address?"
