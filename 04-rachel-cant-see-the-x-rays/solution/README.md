# Experimentation

* I added the devices and assigned them IP addresses.
* Based on error messages that I had in previous exercises, I had the intuition that the default gateway was a special IP address that A uses when it wants to send a message to B, but B is in a different network. In these situations, gateways work as an intermediate station.
* Here you can see my configuration.

![](../../img/04-rachel-cant-see-the-x-rays/Pasted%20image%2020261204152212.png)

* I tried to send an ICMP packet to the router (default gateway address), but it didn't work either.
* The packet doesn't even get out of Rachel's computer.
* My first conclusion was that the problem was in Rachel's computer.

That was wrong. I noticed that the triangles on the cable were upside down, and I thought these triangles appear when we use the wrong type of cable. So my second conclusion was that we weren't using the correct cable. It was valid abductive reasoning, but the conclusion was false.

![](../../img/04-rachel-cant-see-the-x-rays/Pasted%20image%2020261204153153.png)

After reading the [Packet Tracer help on connections](https://tutorials.ptnetacad.net/help/default/connectionsLinks.htm), I realized that these triangles meant that the link integrity test failed. In other words, they tell us that the link is down, which can happen for several reasons: for example, the wrong cable, a bad configuration on computer A, or a cable that isn't connected at the other end.

Claude explained to me that the router had the port down by default. After I turned the ports on, it worked.

# Extra experimentation

![](../../img/04-rachel-cant-see-the-x-rays/Pasted%20image%2020261205154712.png)

* When B has a correctly configured default gateway and A doesn't, B can send packets to A, but A can't send packets to B.

# Solution

![Ping from Rachel's computer to the X-ray computer in simulation mode](../../img/04-rachel-cant-see-the-x-rays/result.gif)

## Decisions

### 1) Turn on the port status for the router's Ethernet interfaces

* By default, the port status on Cisco routers is off, so we have to turn on the port status for both interfaces. Otherwise, the link integrity test fails, and the hosts that are connected to the router think that they have no connection.

![](../../img/04-rachel-cant-see-the-x-rays/Pasted%20image%2020261205161246.png)

### 2) Straight-through cable

* PCs and routers are the same type of device for the cable rule, so the classic choice is a crossover cable. Straight-through cables also work here, because the 1941's Gigabit Ethernet ports support Auto-MDIX.

## Explanations

### 1) CDP packets

* Cisco Discovery Protocol lets Cisco devices announce themselves to their direct neighbors. It has nothing to do with the pings, so just ignore these packets.

![](../../img/04-rachel-cant-see-the-x-rays/Pasted%20image%2020261205163230.png)

### 2) How the router modifies packets

* Routers change the Ethernet destination. In this example, the packet's route is A -> router -> B. The router has to change the destination MAC address to B's MAC address.

![](../../img/04-rachel-cant-see-the-x-rays/Pasted%20image%2020261205202805.png)

# Problem-solving questions

* We want to send a packet between two devices that are in different networks. Which device could we use?
* How do we tell a computer to use X as the router's IP address?

# Conceptual questions

* What is a default gateway?
* Does a router have IP addresses?
* Does a router have a MAC address?
* What is a link segment?
* What is a link integrity test?
* What is autonegotiation?
* What is a router?