<p align="center">
  <img src="../img/04-rachel-cant-see-the-x-rays/rent-bar.svg" width="500" alt="Rent bar: 520 of the 650 rent saved, plus 70 for this job">
</p>

# Context

Theo paid you on Friday, so you have 520 saved for the rent. It's 650, so you still need 130. On Sunday evening, Megan called. She runs Harbor Hill Dental, and Theo is one of her patients. Her receptionist can't open the X-rays from the front desk. She offered 70 corins to fix it on Monday morning.

<p align="center">
  <img src="../img/04-rachel-cant-see-the-x-rays/characters.svg" width="700" alt="Mosaic of the three characters: Jax (you), Megan (dentist, runs Harbor Hill Dental) and Rachel (receptionist at Harbor Hill Dental), each with their name and role">
  <br><em>The people in this story.</em>
</p>

Harbor Hill Dental has a reception area and one treatment room behind it. Rachel books appointments on Rachel's computer, at the front desk. The X-ray computer stands on a cart next to the chair, and it stores every patient's X-rays. A different company set up each computer, and each one left a sticker with its IP address, mask and gateway. Last week, Megan bought a used router from a dentist who retired. It's still in its box on the front desk.

<p align="center">
  <img src="../img/04-rachel-cant-see-the-x-rays/clinic.svg" width="560" alt="Drawing of Harbor Hill Dental: in the reception, Rachel stands at an orange desk with her computer, a sticker above it reading 172.16.4.20, 255.255.255.0, gw 172.16.4.1, and a red box labeled ROUTER; Jax and Megan stand next to the desk; behind a wall, the treatment room has a dental chair and the X-ray computer on a cart, with a sticker reading 192.168.50.10, 255.255.255.0, gw 192.168.50.1">
  <br><em>Harbor Hill Dental on Monday morning.</em>
</p>

<p align="center">
  <img src="../diagrams/04-rachel-cant-see-the-x-rays/clinic-today.svg" width="560" alt="Deployment diagram of Harbor Hill Dental today: Rachel's computer and the router, still in its box, in the reception; the X-ray computer in the treatment room; nothing is connected">
  <br><em>Harbor Hill Dental today.</em>
</p>

<p align="center">
  <img src="../diagrams/04-rachel-cant-see-the-x-rays/uc-devices.svg" width="700" alt="Mosaic of two use case diagrams: Rachel's computer (book and change appointments, send X-ray copies to patients and insurers) and the X-ray computer (take X-rays of a patient's teeth, compare X-rays from different visits)">
  <br><em>What each device is for.</em>
</p>

# Read this first

## The router Megan bought

- **Read** the [Packet Tracer help page on routers](https://tutorials.ptnetacad.net/help/default/devicesAndModules_routers.htm), only the entry for the 1941 router.
- **Why** this is the model Megan bought, and the one you'll use in Packet Tracer. Notice how many Ethernet ports it has.

# The problem

## Problem 1: Rachel's computer can't reach the X-ray computer

Patients and insurers often ask for copies of X-rays. Rachel's computer isn't connected to the X-ray computer. Their stickers don't match either: Rachel's computer is 172.16.4.20, and the X-ray computer is 192.168.50.10, both with mask 255.255.255.0. So Rachel takes a USB stick to the treatment room. If Megan is with a patient, Rachel waits outside the door.

<p align="center">
  <img src="../diagrams/04-rachel-cant-see-the-x-rays/rachel-sends-x-rays.svg" width="460" alt="Flow diagram with lanes for Rachel and the X-ray computer: a patient asks for a copy of their X-rays, Rachel takes a USB stick to the treatment room, waits outside if Megan is with a patient, the X-ray computer copies the X-rays onto the stick, Rachel walks back to the front desk and emails the copy from her computer">
  <br><em>How Rachel sends a copy of X-rays today.</em>
</p>

## Constraints

- Nobody can change the network settings on either computer. Both companies lock them with an administrator password, and changing them would end Megan's support contracts.
- Each computer has one network socket.
- Megan won't buy anything else. She has the router, and a box of cables in the storage closet.
- You can configure the router however you need.

# Your task

- Make Rachel's computer and the X-ray computer reach each other in Cisco Packet Tracer.
- Use `PC-PT` for both computers and `1941` for the router.
- Set both computers exactly as their stickers say.

# Deliverables

- `solution/pkt/solution.pkt`, your Packet Tracer file, with the two computers and the router working
- `solution/README.md`, where you
    1. Show a screenshot from Packet Tracer that proves the X-ray computer answers Rachel's computer, and one that proves Rachel's computer answers the X-ray computer.
    2. Justify the settings you gave each port of the router.
    3. Explain why the switch from Gull Point Tackle wouldn't have been enough here.
    4. (Optional) Write about your experiments.

# Useful material

- [Packet Tracer help: routers](https://tutorials.ptnetacad.net/help/default/devicesAndModules_routers.htm)
- [Packet Tracer help: connections and links](https://tutorials.ptnetacad.net/help/default/connectionsLinks.htm)
- [Packet Tracer help: simulation mode](https://tutorials.ptnetacad.net/help/default/mode_simulation.htm)

# Concepts you need to know

## Networking concepts

- What is a router?
- What is a default gateway?
- How does Rachel's computer decide whether to send a packet straight to its destination or to its default gateway?
- Why can't Rachel's computer reach the X-ray computer through a switch, with the settings on their stickers?
- Which IP address does a router port need, to be the default gateway of the computer plugged into it?
- Why does each port of a router belong to a different network?

## Packet Tracer

- How do I add a 1941 router in Packet Tracer?
- Which type of cable connects Rachel's computer straight to a port of the router?
- How do I give an IP address to a port of a router in Packet Tracer?
- How do I check, in Packet Tracer, whether a port of the router is turned on?
- How do I check, from Rachel's computer, that the X-ray computer answers?
- How do I see, in simulation mode, which device a packet from Rachel's computer goes to first?
