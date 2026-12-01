<p align="center">
  <img src="../img/03-one-port-three-computers/rent-bar.svg" width="500" alt="Rent bar: 475 of the 650 rent saved, plus 45 for this job">
</p>

# Context

Two weeks after you fixed Ivy's computer, Theo called again. He has hired Wes, who repairs fishing reels three days a week at a bench in the corner of the shop. Wes needs the stock spreadsheet too, and he can't get to it. Theo offered 45 corins to come by on Friday morning. With his last payment, you have 475 saved for the rent. It's 650, so you still need 175.

<p align="center">
  <img src="../img/03-one-port-three-computers/characters.svg" width="800" alt="Mosaic of the four characters: Jax (you), Theo (owner of Gull Point Tackle), Ivy (works the counter) and Wes (repairs reels at Gull Point Tackle), each with their name and role">
  <br><em>The people in this story.</em>
</p>

Theo bought Wes a second-hand computer, and it sits on the repair bench next to a box of spare springs. Ivy's computer is still cabled to Theo's computer, with the settings you gave it last time. Theo's computer has a single network socket, and Ivy's cable is in it. Last week, a marina down the coast closed, and Theo bought its old switch for almost nothing. It's still in its box on the counter.

<p align="center">
  <img src="../img/03-one-port-three-computers/repair-bench.svg" width="560" alt="Drawing of Gull Point Tackle: Wes in a red beanie at the repair bench with his computer and a reel, Ivy's computer on the counter with an orange box labeled SWITCH next to it, a blue cable along the floor from Ivy's computer to Theo's computer in the back office, and Jax and Theo standing in the shop">
  <br><em>Gull Point Tackle on Friday morning.</em>
</p>

<p align="center">
  <img src="../diagrams/03-one-port-three-computers/shop-today.svg" width="560" alt="Deployment diagram of Gull Point Tackle today: Wes's computer at the repair bench, not connected; Ivy's computer and the switch, still in its box, at the counter; a cable from Ivy's computer to Theo's computer in the back office">
  <br><em>Gull Point Tackle today.</em>
</p>

<p align="center">
  <img src="../diagrams/03-one-port-three-computers/uc-devices.svg" width="800" alt="Mosaic of three use case diagrams: Ivy's computer (ring up sales, check whether an item is in stock), Theo's computer (keep the stock spreadsheet up to date, order bait and tackle from suppliers) and Wes's computer (check whether a spare part is in stock, log each repair and its price)">
  <br><em>What each device is for.</em>
</p>

# Read this first

## The switch Theo bought

- **Read** the [Packet Tracer help page on switches](https://tutorials.ptnetacad.net/help/default/devicesAndModules_switches.htm), only the entry "Switch: 2960-24TT".
- **Why** this is the model Theo bought from the marina, and the one you'll use in Packet Tracer.

## What a switch is for

- **Read** *The TCP/IP Guide* (Charles M. Kozierok), section "Segments, Networks, Subnetworks and Internetworks", page 2, only the entry "Internetwork (or Internet)". Stop at the end of that entry.
- **Why** it says where a switch fits. A switch links computers into one network, which is the idea behind Theo's purchase.

# The problem

## Problem 1: Wes's computer can't reach Theo's computer

Several times a day, Wes opens a reel and finds a broken spring or a worn gear. Whether the part is in stock is in the spreadsheet on Theo's computer. Wes's computer isn't connected to anything, and Theo's only network socket already holds Ivy's cable. So Wes writes the part number on a slip and walks to the back office. If Theo is on the phone with a supplier, Wes waits.

<p align="center">
  <img src="../diagrams/03-one-port-three-computers/wes-checks-parts.svg" width="460" alt="Flow diagram with lanes for Wes and Theo's computer: Wes opens a reel and finds a broken part, writes the part number on a slip, walks to the back office, waits until Theo is free, Theo's computer shows the stock spreadsheet, and Wes walks back to the bench">
  <br><em>How Wes checks for a spare part today.</em>
</p>

## Constraints

- Nobody can change the network settings on Theo's computer. Owen is still on the fishing boat, and only he knows the administrator password.
- Each computer has one network socket. Theo won't open a computer to add another one.
- Theo won't buy anything else. He has the switch, and a drawer full of cables.
- You can change anything on Ivy's computer and Wes's computer.

# Your task

- Get the three computers working through the switch in Cisco Packet Tracer.
- Use `PC-PT` for the computers and `2960-24TT` for the switch.
- Set Theo's computer exactly as Owen's note says: 10.20.30.70 with mask 255.255.255.192.

# Deliverables

- `solution/pkt/solution.pkt`, your Packet Tracer file, with the three computers and the switch working
- `solution/README.md`, where you
    1. Show a screenshot from Packet Tracer that proves Theo's computer answers Wes's computer, and one that proves it still answers Ivy's.
    2. Justify the settings you gave Wes's computer.
    3. (Optional) Write about your experiments.

# Useful material

- [Packet Tracer help: logical workspace](https://tutorials.ptnetacad.net/help/default/workspace_logical.htm)
- [Packet Tracer help: connections and links](https://tutorials.ptnetacad.net/help/default/connectionsLinks.htm)
- [Packet Tracer help: simulation mode](https://tutorials.ptnetacad.net/help/default/mode_simulation.htm)
- [Packet Tracer help: switches](https://tutorials.ptnetacad.net/help/default/devicesAndModules_switches.htm)

# Concepts you need to know

## Networking concepts

- What is a network switch?
- Why can't a third computer join the cable between Ivy's computer and Theo's computer?
- Which IP addresses can Wes's computer use to be in the same network as Theo's computer?
- What is a MAC address?
- What is an Ethernet frame?
- How does a switch decide which ports to send a frame out of?
- What does a switch do with a frame for a computer it hasn't heard from yet?
- What is a switch's MAC address table?

## Packet Tracer

- How do I add a 2960-24TT switch in Packet Tracer?
- Which type of cable connects Wes's computer to the switch?
- What do the colors of the lights on a switch port mean in Packet Tracer?
- How do I check, from Wes's computer, that Theo's computer answers?
- How do I find the MAC address of Wes's computer in Packet Tracer?
- How do I see, in simulation mode, which ports of the switch a frame leaves from?
- How do I see the switch's MAC address table in Packet Tracer?
