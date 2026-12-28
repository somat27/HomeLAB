# How the lab took shape

[Home](../README.md) · [Build log](build.md) · [Diagrams](diagrams.md)

I’d wanted one place for my family’s photos for a while. When a colleague started building a homelab, I got curious and started reading about what I could run at home. The photo library gave me a practical place to start. I recovered pictures from old drives and other media, and I still add photos from my phone by hand.

The setup grew over time. These are the trade-offs I can see in it today.

## A mini PC alongside a NAS

The HP runs virtual machines and containers on local NVMe storage. The NAS holds the photo library and archives as well as running applications of its own. I can restore a guest without relying on its original disk. Both machines still share a physical location and a UPS.

## Proxmox and recovery boundaries

A small Linux service can share the host kernel in LXC. A VM has its own kernel and can be restored as a unit. That extra isolation costs memory, and restoring a whole VM also rolls back the other services inside it. [A worked example](platform.md#synthetic-example) shows where that matters.

## A 10-inch rack

The 8U frame accommodates a mini PC, networking equipment and a two-bay NAS. Desktop devices need mounts, and short cables can hide the link lights. The assembly itself went smoothly. [The parts list](rack.md) records what fit.

## Where MaGo came from

Some ideas came from things I found online, others from AI suggestions. The useful question for each automation is what happens when something changes halfway through. For example, a subtitle translation can outlive the video it was made for. The [worker](projects.md#portuguese-subtitles) checks the source again before publishing.
