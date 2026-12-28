# What could I recover?

[Home](../README.md) · [NAS](nas.md) · [Restore experiment](recovery.md)

![Pick an archive, restore in isolation and exercise a function.](../assets/restore.png)

A file listing can tell me an archive exists. To find out whether I can use it, I need a test that matches the data.

| Data | Evidence so far | Next check |
| --- | --- | --- |
| Photo originals | I recovered photos from older media and add new ones manually. I have yet to test a restore of the current collection. | Recover a sample original from an independent copy and compare its content. |
| Albums and metadata | The library exposes album organisation. | Rebuild a test album and check membership and dates separately from the image files. |
| Virtual machines | A disposable guest booted after a full restore. | Run an application read against a newer restore. |
| Linux containers | An isolated Pi-hole restore was tested. | Test allowed and blocked lookups on a fresh restore. |
| Host configuration | Host archives exist. | Reconstruct an isolated host and verify that it can load a guest. |
| Application databases | A PostgreSQL export was restored and row counts compared. | Compare business values from a consistent reference snapshot. |
| Media catalogue and subtitles | The worker checks ownership before deleting a generated file. | Recover edited subtitles and watched state alongside a test library. |

## Three different failures

**One drive fails.** RAID 1 provides redundancy within the NAS. Both disks belong to the same system.

**A file is overwritten.** The mirror can faithfully reproduce the error. Recovery needs an older version that survived the change.

**The whole rack is unavailable.** A guest backup on a separate machine helps with a failed compute host. That alone cannot establish recovery after losing the whole rack.

These observations apply to the specific checks described here. The next priority is an independently stored copy of irreplaceable files and a timed recovery drill.
