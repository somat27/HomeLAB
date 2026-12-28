# Somat’s homelab

I run my media library, personal tools and development services in a DeskPi RackMate T1 (8U). The router, switch and mini PC sit in [3D-printed mounts](notes/rack.md#3d-printed-mounts). The patch panel is printed too. A Wi-Fi unit and a two-bay NAS share the bottom shelf, with the UPS beside the rack.

![DeskPi 8U front view with router, patch panel, switch, mini PC, Deco and NAS. The Eaton UPS stands to the left.](assets/homelab.png)

[Hardware](#hardware) · [NAS](#nas) · [Services](#services) · [Projects](#projects) · [History](#history) · [Ideas](#ideas) · [Experiments](#experiments)

## Hardware

[Inside the rack](notes/rack.md) · [Drives and storage](notes/rack.md#storage) · [Power and shutdown](notes/rack.md#power)

| Use | Equipment | Details |
| --- | --- | --- |
| Rack | DeskPi RackMate T1 | 10-inch, 8U. Vented top, side panels, two handles and a lower shelf |
| Compute | HP Elite Mini 800 G9 | Core i5-12500T, 32 GB DDR5, 1 TB NVMe |
| Storage | UGREEN DXP2800 | Intel N100, 8 GB RAM, two mirrored 10 TB drives |
| Networking | GL.iNet Beryl AX, UGREEN 35372EU, TP-Link Deco S7 | 8 PoE ports, 2 uplinks, 8-position patch panel and Wi-Fi |
| Power | Eaton 5E 1600 G2 | 1600 VA / 900 W, battery backup for the entire lab |

The mini PC gives me fast storage for guests. The NAS has room for media and backup archives. The mirror helps when a drive fails, but it also mirrors mistakes. That’s why I [test restores separately](notes/recovery.md).

## NAS

I use the UGREEN app on my phone and **UGOS Photos** to browse my photo library. The same NAS stores Proxmox recovery archives and runs **MaGo Media**, the services around Jellyfin.

[Photos and albums](notes/nas.md#photos-from-my-phone) · [Host, VM and container backups](notes/nas.md#proxmox-backups) · [Media and metadata](notes/nas.md#mago-media)

## Services

A snapshot of what I use, based on my December 2026 inventory.

| Area | What I use |
| --- | --- |
| Hosting | Proxmox VE for VMs and Linux containers, Docker for packaging and Coolify for deployments |
| Storage | UGOS Pro and Btrfs, with SMB and NFS for file sharing |
| Networking | Pi-hole for DNS filtering and Tailscale for remote access |
| Monitoring | Pulse for infrastructure metrics and logs, Uptime Kuma for availability checks |
| Media | Jellyfin for playback, Seerr for requests and Bazarr for subtitles |
| Library management | Sonarr, Radarr, Prowlarr and qBittorrent |

[How I decide what shares a VM](notes/platform.md) · [DNS and power checks](notes/continuity.md)

## Projects

### MaGo Media

MaGo Media is the system I run around Jellyfin. Seerr handles requests, Radarr and Sonarr manage the library, and Jellyfin serves the result. My own code handles the awkward parts, like what to do when a film arrives without Portuguese subtitles.

![Seerr sends requests to Radarr or Sonarr. They manage downloads and imports. Jellyfin serves the library while subtitle and statistics services work in the background.](assets/media.png)

[Follow a request](notes/projects.md#from-request-to-playback) · [How the subtitle worker avoids overwriting files](notes/projects.md#portuguese-subtitles)

### Proxmox notifications

I wrote an integration that forwards Proxmox events to Pulse. It stores pending work in SQLite so an interruption doesn’t immediately lose an alert. The tricky part is deciding when a delivery is complete. [How retries can duplicate an alert](notes/events.md).

### DNS automation

I use Pi-hole for filtering and synchronize settings across resolvers. Matching settings are only part of the job. I also want to know whether a device can keep looking up names when a resolver stops answering. [What I’ve checked so far](notes/continuity.md#dns).

## History

![A year in the lab, from the switch order in December 2025 to a recovery test in December 2026.](assets/history.png)

[Read the build history and how I dated each milestone](notes/history.md)

## Ideas

These are projects I’m considering. None of them is part of the inventory above.

- **Notification bridge** — Extract the integration into a standalone tool with a replaceable destination and a retry policy.
- **Proxmox Backup Server** — Compare storage use and restore time against full guest archives.
- **Paperless-ngx** — Try document search and tagging on a set of synthetic invoices.
- **Immich** — Compare album recovery with UGOS Photos using sample images.
- **Home Assistant** — Explore how to surface power events without depending on an external service.

## Experiments

Both examples run offline with Python 3.9 or later and synthetic data.

| Question | Run from the repository root |
| --- | --- |
| [Can two wrong orders add up to the right total?](notes/recovery.md) | `python3 examples/restore_check.py` |
| [Can one queued event trigger two actions?](notes/events.md) | `python3 examples/delivery_check.py` |

Run all tests with `python3 -m unittest discover -s examples -v`.

[What I keep private](SECURITY.md)
