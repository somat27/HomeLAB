# Inside the DeskPi RackMate T1

[Homelab](../README.md) / Hardware · December 2026

![Rack elevation. Four upper rows sit above a shared shelf. The UPS stands separately on the left.](../assets/homelab.png)

## From the top down

This is a 10-inch, 8U rack. I count rack units from the bottom. The drawing follows the front of the rack and leaves out cable destinations. The lower four units form one open space.

| Position | Equipment | What the front panel gives me |
| --- | --- | --- |
| U8 | GL.iNet Beryl AX (GL-MT3000) | Power, two Ethernet sockets and USB. |
| U7 | 3D-printed eight-position RJ45 panel | A row of individual couplers keeps the longer cable runs behind the panel. |
| U6 | [UGREEN 35372EU](https://eu.ugreen.com/pt/products/35372eu-amz) | Eight Gigabit PoE ports and two Gigabit uplinks. The shared PoE budget is 60 W. |
| U5 | HP Elite Mini 800 G9 | Front intake, audio and USB ports. |
| U4–U1, left | TP-Link Deco S7 | The cylindrical Wi-Fi unit stands upright with its top grille exposed. |
| U4–U1, right | UGREEN DXP2800 | Both drive trays face forward. The NAS can stay on the shelf when a tray needs attention. |
| Beside the rack | Eaton 5E 1600 G2 | The power button, indicator and USB connection are accessible from the front. |

The frame has two top handles, a perforated lid, dark transparent sides and a slotted bottom shelf. I use the devices’ own cooling and have no additional rack fans. Short white patch leads loop across the front. The drawing removes them so the equipment stays visible.

## 3D-printed mounts

Three 3D-printed mounts let me fit desktop hardware into the rack. Each one exposes a different part of the device.

- **Beryl AX** — I selected the 10-inch version with a retaining screw from [madmaxx890’s rack mount](https://www.printables.com/model/1177033-glinet-beryl-ax-6-inch-or-10-inch-rack-mount/files) (`glinet-beryl-ax-10i-rm_with_secure_screw.stl`). The cutout frames the connector side. I can unplug a cable without reaching behind the rack.
- **UGREEN 35372EU** — [LabRax CM742 mount](https://makerworld.com/en/models/2533145-labrax-ugreen-cm742-switch-mount#profileId-2979233) is the design used for this switch. The switch sits directly below the patch panel, keeping the patch leads short. The trade-off is that some LEDs are hard to see from above.
- **HP Elite Mini 800 G9** — The PC sits horizontally above the shelf. The opening leaves the front grille clear and the USB ports within reach.

The fourth printed part is the patch panel. Its eight openings hold separate RJ45 couplers. I fitted deleyCON couplers and used short DIGITUS patch leads.

| Part | Specification |
| --- | --- |
| DIGITUS 10-inch shelf | Supports the Deco and NAS side by side |
| [deleyCON keystones](https://www.amazon.es/dp/B07NHYL6ML) | Eight shielded Cat 6A female-to-female RJ45 couplers |
| [DIGITUS patch leads](https://www.amazon.es/dp/B0785KQBH3) | White Cat 6 S/FTP, 25 cm, pack of ten |

## Compute

| Component | HP Elite Mini 800 G9 | UGREEN DXP2800 |
| --- | --- | --- |
| Operating environment | Proxmox VE | UGOS Pro |
| Processor | Intel Core i5-12500T, 6 cores / 12 threads | Intel N100, 4 logical CPUs |
| Memory | 32 GB DDR5 | 8 GB |
| Integrated graphics | Intel UHD Graphics 770 | Intel UHD Graphics |
| Ethernet controller | Intel I219-LM | Intel I226-V |
| Main storage | Kioxia KBG40ZNV1T02 NVMe, 1 TB class | Two ST10000VN000-3AK101 hard drives, 10 TB each |

I use the mini PC for virtual machines and Linux containers. The choice of guest matters when I need to undo a change. [How I choose a recovery boundary](platform.md).

## Storage

The NAS runs Btrfs on a two-disk RAID 1 mirror. Both members were active when I checked. The two drives provide 20 TB of raw capacity. Mirroring leaves about 10 TB before overhead, or roughly 9.1 TiB. That figure describes capacity, not free space.

The mirror can keep a copy of the data available after one disk fails. It also reproduces accidental changes. I keep backup archives and test recovery separately. [A restore that passes two checks and still contains wrong values](recovery.md).

## Power

![The Eaton UPS covers the network, compute host and NAS.](../assets/power.png)

The Eaton protects the entire homelab, including the network equipment, compute host and NAS. Keeping the switch and router on battery power means the network can stay up while the machines shut down.

The Eaton 5E 1600 G2 reports a rating of **1600 VA / 900 W** and a lead-acid battery. Network UPS Tools reads it over USB using the `usbhid-ups` driver. The two ratings describe apparent and real power. Neither tells me how many minutes I have during an outage.

I keep three questions separate when reviewing a power event.

1. Did the monitor report the transition to battery and the return to mains power?
2. Did the shutdown logic cancel pending work after a short interruption?
3. Under a sustained outage, did the protected equipment finish shutting down before the battery ran out?

USB monitoring was available at the time of the inventory. I have not measured runtime under load or verified a full shutdown in this review. [Proposed continuity checks](continuity.md#ups).

## How I checked the inventory

The physical layout comes from front, side and rear photographs. I checked CPU, memory, storage models and controllers against read-only hardware reports. RAID membership and the filesystem came from the NAS. The UPS ratings came from its USB telemetry. The photographs, device identifiers, cable labels and port assignments stay private.
