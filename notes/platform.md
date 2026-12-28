# Choosing a recovery boundary

On a mini PC, sharing a guest saves memory. Before grouping services in Proxmox VE, I ask which ones I can safely roll back together.

## Isolation

![Proxmox manages virtual machines, containers and guest backups.](../assets/guests.png)

I use a Linux container (LXC) for a small service that can share the host kernel. I give a service its own virtual machine when it needs an independent OS upgrade cycle or a separate whole-machine restore. Each VM costs memory and adds an OS to maintain.

## Synthetic example

Imagine a shop with a product catalogue and an order ledger. A bad import corrupts the catalogue at noon. Customers keep placing orders until 13:00.

Restoring both databases to 11:55 would erase the later orders. I’d restore the catalogue into a temporary copy, check that the products referenced by those orders still exist, then replace only the damaged catalogue. If the backup tool can only restore whole machines in place, I’d put the ledger in a separate VM.

## Storage

A disk mirror can keep data available after a drive fails. It also mirrors deletions. I keep older backups and [test what a restore preserves](recovery.md).
