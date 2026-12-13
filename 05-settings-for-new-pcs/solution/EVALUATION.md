# Evaluation

Evaluator's notes from the quiz on 2026-12-12. They're for the next session, so it can know how much the learner knows and guide the next questions and problems. The quiz was one question at a time, and the learner answered all five.

## Concepts to look up

### Why broadcasts stop at the router, and how DHCP crosses it anyway

* **Read:** *The TCP/IP Guide* (Charles M. Kozierok), "DHCP/BOOTP Relay Agents" (in the BOOTP section, which DHCP reuses).
* **Why:** in question 3, the learner said a Discover wouldn't reach a server on another network because "DHCP is used within a network". The conclusion is right, but the reason is wrong.

### The three allocation mechanisms

* **Read:** RFC 2131, section 1, the paragraph that starts "DHCP supports three mechanisms for IP address allocation".
* **Why:** the learner's answer mixed them up with network size.

## What the learner got wrong

* **"Maximum Number of Users: 200" with a pool starting at 192.168.20.100.** That pool runs past .199 up to .254, which breaks the constraint. It should be 100. The learner fixed it during the quiz by counting.
* **"A DHCP server is supposed to handle the configuration of the networks it belongs to."** Wrong reason. A router never forwards a broadcast like 255.255.255.255, because a broadcast means "everyone on this network". Real networks often use one central DHCP server for many networks. The router forwards Discovers to it as a relay agent (on Cisco, `ip helper-address`).
* **The question "Why does DHCP operate over TCP instead of UDP?"** It's backwards: DHCP uses UDP. The answer itself is right: TCP connects exactly two hosts, so it can't broadcast.
* **Allocation mechanisms.** The answer tied manual and automatic allocation to having few computers. In fact:
  * **Manual:** the administrator ties an address to a client's MAC address, and the server always gives that one.
  * **Automatic:** the server picks an address from the pool and gives it forever.
  * **Dynamic:** the server picks one and lends it for a limited time, the lease.

  Manual allocation suits devices that need a stable address but should still be managed centrally, like printers. The learner's point that a DHCP server can't get its own address from DHCP is right.
* **"The server broadcasts because DHCP operates on top of IP."** That isn't the reason. The client has no address yet, so it can't be reached by unicast. The learner also said that, so the core idea is there.

## Too far from reality

* **DNS server 0.0.0.0 in the pool.** Real DHCP servers always hand out a DNS server. Without one, PCs can use IP addresses but not names.
* **One DHCP server.** It's fine for a small office, but if S fails, new PCs get nothing. Larger networks run two servers that share the pool. The learner's answer to Bob touched on this.
* **A separate server for DHCP in a small office.** It works, but small offices usually let the router do DHCP. Cisco routers can, through the CLI.

## Understood

* **The four-message exchange (Discover, Offer, Request, Ack)**, with screenshots of each message in simulation mode.
* **Addresses in the Discover.** Source 0.0.0.0 and destination 255.255.255.255, and what each one means.
* **Why the Request is broadcast too.** It tells every server which offer was chosen, so the others can release theirs. This is a strong insight.
* **Bob's design.** The learner saw that step 5 is unnecessary, and that the design ignores several servers and settings beyond the IP address.
* **TCP can't broadcast.**
* **The server keeps a table of leases.**
* **DHCP's layer.** The learner knew it's layer 7 and questioned it, because its job is to configure layer 3. They now know layers are assigned by position in the stack (DHCP over UDP over IP), not by topic.

## Partly understood

* **Allocation mechanisms**, see above.
* **Why routers stop broadcasts.** The learner reached the right answer, but not from the rule that broadcasts never leave their network.

## Not covered yet

* DHCP relay agents.
* Several routers and routing tables (static routes).
* DNS.

## Next steps

### 1. Static routes

* **Topics:**
  * Routing table
  * Static route
* **Builds on:** the learner knows that a router joins the networks plugged into it and acts as their gateway.
* **Situation:** two routers in a row, each knowing only its own networks.

### 2. DHCP relay

* **Topics:**
  * DHCP relay agent
* **Builds on:** level 04's router and level 05's DHCP.
* **Situation:** one DHCP server must give settings to PCs on two networks joined by a router.

## Reading before the next level

* *The TCP/IP Guide*, "DHCP/BOOTP Relay Agents".
