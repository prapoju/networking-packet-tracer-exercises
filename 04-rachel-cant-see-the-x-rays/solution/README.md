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

* PCs and routers are the same type of device for the cable rule, so the classic choice is a crossover cable.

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
* A is connected to B. A says that its port is down. Where is the problem?
* Explain why switches work out of the box, whereas routers don't.

# Conceptual questions

* What is a default gateway?
* When A wants to send a packet to B, and A and B are in different networks, the default gateway works as an intermediate station. What would be the upsides and downsides of temporarily setting the packet's destination IP address to the gateway's IP address?
* Why does a router have an IP address?
* Does a router have a MAC address?
* What is a link segment?
* What is a link integrity test?
* What is autonegotiation?

## Answers

1. **We want to send a packet between two devices that are in different networks. Which device could we use?**
   A router.
2. **How do we tell a computer to use X as the router's IP address?**
   By assigning X as the default gateway address.
3. **A is connected to B. A says that its port is down. Where is the problem?**
   The problem could be in A, B, or the cable. Ports are down when link integrity tests fail, which can happen for a number of reasons.
4. **Explain why switches work out of the box, whereas routers don't.**
   Routers are at layer 3 in the OSI model, thus we need to assign them IP addresses. On the other hand, connecting networks without doing an appropriate security configuration might be risky.
5. **What is a default gateway?**
   It's the IP address of the temporary station where packets that don't belong to a host's network are sent.
6. **When A wants to send a packet to B, and A and B are in different networks, the default gateway works as an intermediate station. A never writes information about next hop destinations in the packet. What would be the upsides and downsides of temporarily setting the packet's destination IP address to the gateway's IP address?**
   * Downsides:
     * It could become a bottleneck in a network with a lot of traffic, or in a big intranetwork.
     * It would mean developing a whole new protocol to standardize the process.
   * Upsides:
     * It would make it easier to debug and detect errors if we develop this new protocol. 
