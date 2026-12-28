# What I use the NAS for

[Homelab](../README.md) / [Hardware](rack.md#storage) / [Media](projects.md)

My UGREEN DXP2800 holds three very different kinds of data. A family photo is an original. A Proxmox archive is a recovery copy. A Jellyfin thumbnail can be generated again. That distinction matters more to me than the size of each folder.

## Photos from my phone

I use the UGREEN mobile app on my phone and UGOS Photos on the NAS. Photos indexes a shared folder and presents the library independently of the underlying file browser. I can browse by folder, organise personal or shared albums and review similar or duplicate images.

I checked the library and its folder settings without opening individual photos. A photo appearing in the library tells me the NAS can index it. It doesn't tell me whether every original has arrived, whether uploads run automatically or whether a second independent copy exists.

## Proxmox backups

I keep recovery archives on separate hardware from the virtualization host. The NAS inventory includes three kinds of archive.

| Archive | Recovery question |
| --- | --- |
| Host | Could I reconstruct the host environment needed to run the guests? |
| Virtual machine | Does a restored guest boot and expose the expected application data? |
| Linux container | Can the service start in isolation and answer a functional check? |

I have restored a VM into a disposable guest and tested a Pi-hole restore in isolation. Those checks apply to specific backups. A VM boot test says nothing about the photo library, and the presence of host archives doesn't establish that I can rebuild the entire host.

The [disk mirror](rack.md#storage) handles a drive failure. A deletion can affect both disks. For a small, reproducible example of how a restore can look correct while the data is wrong, see [the SQLite experiment](recovery.md).

## MaGo Media

The NAS runs Jellyfin and the supporting tools for requests, library management, subtitles and playback statistics. The video file is only part of the experience. The catalogue, watched state and manually edited subtitles can carry work that a fresh library scan won't reproduce.

One example is the [subtitle worker](projects.md#portuguese-subtitles). It keeps a record of the file it generated. If I edit that file, the worker can tell that its copy has changed and leaves it alone when another subtitle track appears.

[Follow a request through MaGo Media](projects.md#from-request-to-playback)

## Other jobs

SMB and NFS provide file sharing. Docker runs applications alongside the storage services. I also use Pi-hole for DNS filtering and Uptime Kuma for availability checks. These have different failure modes from file storage, so I [check DNS from a client](continuity.md#dns) as well.
