# Evaluation

Evaluator's notes from the quiz on 2026-12-05. They're for the next session, so it can know how much the learner knows and guide the next questions and problems. The quiz was one question at a time, and the learner answered all five.

## Concepts to look up

### Who decides to use the default gateway

* **Read:** *The TCP/IP Guide* (Charles M. Kozierok), "IP Datagram Direct Delivery and Indirect Delivery (Routing)".
* **Why:** in question 5, the learner said that "ARP or ICMP processes" check whether the destination is in the same network. It's the IP layer of the sending computer that makes that check, for every packet. ARP only runs afterwards, to find the MAC address of the next device: the destination itself, or the gateway.

## What the learner got wrong

* **"The first thing that ARP or ICMP processes do is checking if the destination host is in the same network."** Partly wrong. The check belongs to IP. ICMP is just the message being sent. ARP comes after the check, to find the MAC address of whichever device IP chose.
* **"A switch doesn't even have an IP address, therefore nothing works."** Wrong reason, right conclusion. A 2960 switch can have an IP address, for managing it remotely. The real reason is that a switch only forwards frames inside one network. It never moves packets from one network to another, so nobody would answer for 172.16.4.1. Rachel's computer would ask for the gateway's MAC address with ARP and get no reply.
* **CDP was described as "for negotiation between Cisco devices".** Corrected in the solution. CDP lets Cisco devices announce their name, model and port to their direct neighbors.

## Too far from reality

* **One computer on each router port.** It works, but a real clinic would put a switch behind each router port, so more devices could join each network later. The router's job would stay the same.
* **Configuring the router through the Config tab.** Real Cisco routers have no Config tab. Technicians use the CLI, where a port is turned on with a command. The Config tab shows the equivalent command at the bottom, which is a good way to learn it.

## Understood

* **The default gateway.** The learner guessed its role from earlier error messages before reading about it, then confirmed it in Packet Tracer.
* **A router port takes the gateway address of the network it faces.** In question 1, the learner moved the router port to 192.168.50.254 when the sticker changed.
* **Addresses during forwarding.** In questions 2 and 3, the learner said the destination IP stays the X-ray computer's, and the destination MAC is first the router's, then the X-ray computer's.
* **A ping needs both directions.** In question 4, the learner explained that the request arrives but the reply can't leave a computer with no gateway.
* **Routers work at layer 3.**
* **Link down has many causes.** Wrong cable, a port turned off on either end, a loose end. Router ports start turned off.
* **Testing assumptions.** The learner built a separate PC-to-PC test to check a cable theory, and recorded wrong conclusions instead of hiding them.
* **Auto-MDIX.** The learner found that a straight-through cable works between a PC and the 1941, and why.
* **Link integrity test.** The learner read the IEEE background and connected it to the red triangles.

## Partly understood

* **The order of the check and ARP.** The learner knows a computer checks whether the destination is local, but not which layer does it, or that ARP comes after it.

## Not covered yet

* Several routers, and how a router knows about networks that aren't plugged into it.
* The CLI commands for router ports.

## Next steps

### 1. Static routes

* **Topics:**
  * Routing table
  * Static route
* **Builds on:** the learner knows that a router connects the networks plugged into its ports and acts as their gateway.
* **Situation:** two routers in a row, for example two buildings joined by one cable between their routers. Each router only knows its own networks, and the learner has to make it learn about the other side.

## Reading before the next level

* *The TCP/IP Guide*, "IP Datagram Direct Delivery and Indirect Delivery (Routing)".
