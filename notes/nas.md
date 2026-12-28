# What I use the NAS for

[Homelab](../README.md) / [Hardware](rack.md#storage) / [Media](projects.md)

![Photo originals, recovery archives and media share a mirrored NAS.](../assets/storage.png)

My UGREEN DXP2800 holds three very different kinds of data. A family photo is an original. A Proxmox archive is a recovery copy. A Jellyfin thumbnail can be generated again. That distinction matters more to me than the size of each folder.

## Photos from my phone

![Manual uploads from the UGREEN phone app reach a shared folder indexed by UGOS Photos.](../assets/photos.png)

I manually upload photos using the UGREEN app on my phone. Photos indexes a shared folder and presents the library independently of the underlying file browser. I can browse by folder, organise personal or shared albums and review similar or duplicate images.

I also recovered family photos from old drives and other media. That was a way to bring older originals into the collection. [Restoring the current library](protection.md) is a separate exercise, especially if I want the albums back too.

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
