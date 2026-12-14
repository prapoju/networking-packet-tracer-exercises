# Evaluation

Evaluator's notes from the quiz on 2026-12-13. They're for the next session, so it can know how much the learner knows and guide the next questions and problems. The quiz was one question at a time, and the learner answered all four.

## Concepts to look up

### DNS record types and name servers

* **Read:** *The TCP/IP Guide* (Charles M. Kozierok), the section on DNS resource records.
* **Why:** the solution says "NS servers store records". NS is a record type, not a kind of server.

### When DNS uses TCP

* **Read:** *The TCP/IP Guide*, the section on DNS messaging, where it explains when DNS uses UDP and when TCP.
* **Why:** the solution says DNS uses UDP "because reliability is not important".

### Well-known ports

* **Read:** *The TCP/IP Guide*, the section on TCP/IP port numbers and its table of well-known ports.
* **Why:** the learner didn't know DNS uses port 53. Port numbers are central to the CPTS path, which the learner plans to start.

## What the learner got wrong

* **"NS servers store records."** A DNS server, or name server, stores records. NS is one record type: it says which name server is responsible for a domain.
* **"UDP, because reliability is not important."** Reliability matters, since without an answer the name can't be resolved. The client provides it by asking again, so UDP's lower cost is free. DNS also uses TCP, for answers too big for one UDP message and for zone transfers between servers.
* **"An A record stores an IPv4 host."** An A record maps a name to an IPv4 address.
* **"ICMP packets go inside Ethernet packets."** ICMP goes inside an IP packet, which goes inside an Ethernet frame.
* **Port 53.** Unknown before the quiz.

## Too far from reality

* **The DNS server typed by hand on each PC.** Real networks hand it out with DHCP, which the learner left at 0.0.0.0 in level 05.
* **One DNS server.** Real networks give clients two, so names still resolve if one fails.
* **S only knows two names.** A real office DNS server also forwards other questions, like `google.com`, to DNS servers on the internet.

## Understood

* **The client must be told which DNS server to ask**, through its DNS Server setting.
* **A records**, configured correctly for both PCs.
* **The query and the answer**, read field by field in simulation mode: NAME, TYPE 1 and the IP in the answer.
* **Failure tracing.** With a wrong A record, DNS still succeeds, A sends an ARP that nobody answers, and the ping fails. The learner first misread the question, then traced it correctly.
* **TTL and caching.** The learner worked out the meaning of TTL 86400 from the screenshot, and that a cached answer survives S being off.
* **DNS is at layer 7.**

## Partly understood

* **Why DNS uses UDP**, see above.

## Not covered yet

* TCP and UDP ports in general, and the TCP handshake.
* Recursive resolution across several DNS servers.
* Several routers and routing tables (static routes).

## Next steps

### 1. Ports and a web server

* **Topics:**
  * TCP and UDP ports
  * HTTP
* **Builds on:** the learner has seen UDP carry DHCP and DNS, and wants to start the CPTS path, where ports are central.
* **Situation:** A must open a web page from a server, by name.

### 2. Static routes

* **Topics:**
  * Routing table
  * Static route
* **Builds on:** level 04's router and gateway.
* **Situation:** two routers in a row, each knowing only its own networks.

## Reading before the next level

* *The TCP/IP Guide*, the section on TCP/IP port numbers and its table of well-known ports.
