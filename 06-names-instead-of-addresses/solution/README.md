# Interaction

![](../../img/06-names-instead-of-addresses/Pasted%20image%2020261212221706.png)

## A's DNS request

![](../../img/06-names-instead-of-addresses/Pasted%20image%2020261213201829.png)

## The DNS server's answer

![](../../img/06-names-instead-of-addresses/Pasted%20image%2020261213201945.png)

# Configuration

* NS servers store records.
* Records have different types.
* An A record is used to store IPv4 host addresses.

![](../../img/06-names-instead-of-addresses/Pasted%20image%2020261213202350.png)

# Questions

1. **Does DNS operate on top of TCP or UDP?**

   UDP. Reliability is important, but the client handles it itself: if it doesn't receive an answer, it resends the request. So DNS doesn't need TCP's extra cost. DNS also uses TCP in some cases, for answers too big for one UDP message and for zone transfers between servers.

2. **What is an A record in an NS server?**

   A record that stores an IPv4 host.
