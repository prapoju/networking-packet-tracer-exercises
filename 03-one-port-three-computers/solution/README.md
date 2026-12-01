# Experimentation
* I just added the devices and saw what happened.

## Automatic ARP, DTP and STP packets
* As soon as I started simulation mode, this happened.

![](../../img/03-one-port-three-computers/Pasted%20image%2020261128184619.png)

When I restarted the app, only STP and DTP packets were sent.

![](../../img/03-one-port-three-computers/Pasted%20image%2020261128191953.png)

## My first deductions

* Normal computers are not supposed to reply to STP packets.
* The switch is assuming that it has another switch connected.
* Therefore, I have to change the switch configuration.

![](../../img/03-one-port-three-computers/Pasted%20image%2020261129150911.png)


# Explanation

## Gratuitous ARP

* Sometimes devices broadcast gratuitous ARP packets to make the other PCs update their tables.

## STP

* STP is a protocol to prevent problems in networks with link redundancy.
* It blocks and opens ports in a switch to avoid broadcast storms, MAC table crashes or sending multiple copies of the same packet.
* This particular Cisco switch runs an STP process by default and is constantly sending STP packets.



## DTP

![](../../img/03-one-port-three-computers/Pasted%20image%2020261129202115.png)

* DTP packets appear because, by default, switches have trunk negotiation enabled on their ports.

Reading: *CCNA 200-301 Official Cert Guide, Volume 1*, page 248, "VLAN Trunking Configuration".

![](../../img/03-one-port-three-computers/Pasted%20image%2020261129203254.png)

# Solution


![](../../img/03-one-port-three-computers/Pasted%20image%2020261129193020.png)


## Cable: copper straight-through

* Computers and switches operate at different OSI layers. Thus, we have to choose the copper straight-through cable instead of the crossover cable.

## One VLAN

* It is the default configuration in the switch.
* The problem just needs one network. There is no point in overcomplicating things.

## Turning off trunk negotiation

I turned off trunk negotiation on every port.

![](../../img/03-one-port-three-computers/Pasted%20image%2020261129202921.png)

Then I checked again:

![](../../img/03-one-port-three-computers/Pasted%20image%2020261129203202.png)

The Packet Tracer file with the solution: [solution.pkt](pkt/solution.pkt).


# Questions to review in the future

* What is a switch?
* What is a switch table?
* What is DTP?
* What is STP?
* What is a gratuitous ARP packet?
* Why do we say that a switch has a table that maps MAC addresses to network segments?

# Commands I learned

The switch's terminal configuration works in modes.

```
Switch#configure terminal
```

Configure a specific interface:

```
Switch(config)#interface fastethernet 0/1
```

Change the port mode:

```
Switch(config-if)#switchport mode access
```

# Problems

* When I read about switches in *Computer Networking: A Top-Down Approach*, I didn't understand how a switch could send packets to segments.
* I thought that it could only send packets to individual hosts, because I assumed that a switch table only stored one MAC address per interface.
* I was so confused that I thought that, in this context, segments meant TCP segments.
* I was wrong. I had a bad IP address configuration.
* I assumed that there were no IP problems because I copied the previous solution, but my previous solution file was not updated.
* I HAVE TO be more meticulous. I should have put the IP address in the hostname to highlight these things.
