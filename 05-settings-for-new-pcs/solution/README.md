Note: I only explain the DHCP packets. The ARP and ICMP processes are explained in previous problems.

# DHCP natural flow explanation

![](../../img/05-settings-for-new-pcs/Pasted%20image%2020261212124419.png)

## 1) Discover

![](../../img/05-settings-for-new-pcs/Pasted%20image%2020261211201310.png)

## 2) Offer

![](../../img/05-settings-for-new-pcs/Pasted%20image%2020261211204608.png)

## 3) Request

![](../../img/05-settings-for-new-pcs/Pasted%20image%2020261212113613.png)

## 4) Ack

![](../../img/05-settings-for-new-pcs/Pasted%20image%2020261212115059.png)

# ICMP demonstration

![](../../img/05-settings-for-new-pcs/Pasted%20image%2020261212130908.png)

# Configuration

* I configured the network as usual.

![](../../img/05-settings-for-new-pcs/Pasted%20image%2020261212131619.png)

# DHCP server configuration

![](../../img/05-settings-for-new-pcs/Pasted%20image%2020261212192556.png)

# Problem-solving questions

1. **Bob claims that the DHCP protocol could work like this. Can you tell him what the problems with his design are?**

   ![](../../img/05-settings-for-new-pcs/Pasted%20image%2020261212131844.png)

   * It doesn't handle situations where there are several DHCP servers (DHCP Discover). We might want several DHCP servers when we have many hosts, or to handle failures.
   * DHCP servers do more than hand out IP addresses. They also give the gateway and the DNS server.
   * Step 5 is unnecessary. You probably put it there because you thought there was a three-way handshake, as in TCP, but it isn't needed.

2. **A usual DHCP flow is 1) DHCP Discover, 2) DHCP Offer, 3) DHCP Request and 4) DHCP Ack. Why do the client and the server broadcast all of their messages?**

   * The server broadcasts its messages because DHCP operates on top of IP, which means that DHCP packets go inside IP packets. The client doesn't set its IP address until after the DHCP Ack. That's why the server is forced to broadcast its messages.
   * On the other hand, we could argue that the client could unicast its packets to the server from step 3 onward, since it already knows the DHCP server's IP address. But let's remember that DHCP was designed to work in networks with several DHCP servers. Two DHCP servers could answer a Discover with DHCP Offer packets. In this situation, the DHCP Request also implicitly declines the offers from the other DHCP servers.

3. **Why does DHCP operate over TCP instead of UDP?**

   TCP doesn't support broadcasting. This is due to historical and practical reasons. Remember that the internet was created to connect many hosts on different networks. TCP is part of the Internet protocol suite, and its main advantage is reliable communication. We usually want to send messages reliably to a specific host, not to the whole internet.

4. **When is it useful to apply automatic or manual allocation?**

   These types of allocation can be useful when we have just a few computers, because they give us more traceability. For example, a dynamic IP configuration could be a problem for special devices, such as DNS servers or DHCP servers.

5. **Imagine S is moved to a different network, on the other side of R1, and A stays where it is. Would A's DHCP Discover reach S? Why or why not?**

   No, because routers don't forward broadcasts. As we know, routers are the evolution of gateways, which were created to join different networks. There's no practical reason to broadcast messages across such a big network as the internet.

# Theoretical questions

1. **What is DHCP?**

   A protocol that provides host configuration parameters within a network.

2. **In which layer does DHCP operate?**

   It operates over UDP.

3. **What is the usual message flow in a DHCP process?**

   DORA: Discover, Offer, Request and Acknowledge.

4. **What are the three ways of allocating addresses?**

   Manual allocation, dynamic allocation and automatic allocation.
