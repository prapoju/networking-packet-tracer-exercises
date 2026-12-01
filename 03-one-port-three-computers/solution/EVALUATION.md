# Evaluation

Evaluator's notes from the quiz on 2026-11-30. They're for the next session, so it can know how much the learner knows and guide the next questions and problems. The quiz was one question at a time. The learner skipped the mask question and the flooding question, and stopped before answering question 5.

## Concepts to look up

### What the layer rule for cables stands for

* **Read:** *CCNA 200-301 Official Cert Guide, Volume 1* (Wendell Odom), chapter "Fundamentals of Ethernet LANs", the part on straight-through and crossover cables. Search the index for "crossover" if the title differs.
* **Why:** the solution follows Packet Tracer's rule, which is correct: straight-through between devices at different OSI layers, crossover between devices at the same layer. The rule is a shortcut. Underneath, devices at the same layer send on the same wires, so the cable has to swap them. Optional, for going deeper.

### STP on ports with computers

* **Read:** *CCNA 200-301 Official Cert Guide, Volume 1*, chapter "Spanning Tree Protocol Concepts", the parts on PortFast and BPDU Guard.
* **Why:** the learner wanted to remove STP. This is what real networks do instead on ports where a computer is plugged in.

## What the learner got wrong

* **"The switch is assuming that it has another switch connected."** Wrong. The switch can't know what's plugged into a port, so it sends STP frames (BPDUs) on every port, just in case another switch is there. The frames don't mean it's expecting one.
* **"Therefore, I have to change the switch configuration."** Wrong conclusion. The pings already worked before any change, as the learner confirmed in question 4. The real cause of the first failure was the learner's IP settings, which the solution admits.

## Too far from reality

* **STP stays on.** No real network turns off STP to clean up the traffic. If someone plugs a cable between two ports of the same switch, STP is what stops a broadcast storm. On ports with computers, technicians enable PortFast, so the port starts forwarding right away, and BPDU Guard, which shuts the port if a switch shows up there.
* **Setting computer ports to access mode is realistic.** It's good practice. A port that a computer uses doesn't need to negotiate a trunk, and leaving negotiation on is a known security weakness. The learner did it to remove DTP frames from the simulation, but it's also what a careful technician would do.
* **One VLAN is right.** A small shop with three computers needs one network. The learner's reasoning, "there is no point in overcomplicating things", is how real small networks are set up.

## Understood

* **Why the switch is needed.** Each computer has one network interface, so a third computer can't join a cable between two others.
* **Cable choice.** The learner chose the straight-through cable using the Packet Tracer help's rule: devices at different OSI layers, like a switch and a PC.
* **A switch works at layer 2 and reads MAC addresses.**
* **The MAC address table learns by itself, and many addresses can share one port.** In question 4 the learner put Nora's and Ben's computers behind port 24, the port leading to the second switch.
* **What a LAN segment is.** After confusing it with a TCP segment, the learner understood that it's a stretch of network, and that a switch discards a frame whose destination is on the segment it came from.
* **Reusing earlier work.** The learner gave Wes's computer an address from the list made in level 02.
* **Basic switch CLI.** The learner found the command modes, how to select an interface, and how to set access mode, by reading the CCNA guide.
* **Self-correction.** The learner traced the first failure to IP settings copied from an outdated file.

## Partly understood

* **STP.** The learner knows it prevents loops and runs by default, but read the BPDUs as a sign of a problem.
* **Gratuitous ARP.** The learner knows a device announces itself so others update their tables. Not checked further.

## Not covered yet

* **Flooding.** What a switch does with a frame for an unknown destination. The learner refused the question.
* **Theo's question.** It was removed from the level, so the learner never traced in simulation mode which ports a frame leaves from.
* **Question 5.** Whether the first switch even receives a frame from Nora to Ben. Not answered.

## Next steps

### 1. Default gateway

* **Topics:**
  * Default gateway
  * Router
  * Indirect delivery
* **Builds on:** the learner knows that a computer only delivers directly inside its own network, and how a switch joins several computers into one network.
* **Situation:** two groups of computers that must stay in different networks, each on its own switch, with a router between them. The learner has to find out what each computer needs to reach the other network.

## Reading before the next level

* *The TCP/IP Guide*, "IP Datagram Direct Delivery and Indirect Delivery (Routing)".
