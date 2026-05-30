# 🗺️ 3. DNS

> **Instead of relying on hard-to-remember IP addresses, we use something much more human-friendly: domain names.**

---

But, we need a way to map a domain name to it's corresponding IP address.

This is where **DNS (or Domain Name System)** comes in. It maps easy to remember domain names (like [algomaster.io](http://algomaster.io/)) to their corresponding IP addresses.

![DNS](images/03_dns.png)

Here's what happens behind the scenes:

1. When you type `algomaster.io` into your browser, your computer asks a DNS server for the corresponding IP address.
2. Once the DNS server responds with the IP, your browser uses it to establish a connection with the server and make a request.

You can find the IP address of any domain using the **ping** command. Just open your terminal and type ping followed by the domain name. And it'll return the IP address currently assigned to that domain.
