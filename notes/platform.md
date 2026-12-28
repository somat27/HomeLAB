# Choosing a recovery boundary

The lab has two kinds of capacity. The mini PC gives me fast local storage and a limited RAM budget. The NAS gives me room for larger datasets and backup archives. Keeping archives off the virtualization host lets me work on a replacement guest without needing the original guest disk.

## Isolation

I use Proxmox VE with both KVM virtual machines and LXC containers. Docker handles application packaging inside selected environments. I make the placement decision by asking what I would need to restart or restore together.

| Workload characteristic | My starting point | Cost to consider |
| --- | --- | --- |
| Small Linux service with few dependencies | LXC | Shared host kernel |
| Independent OS lifecycle or a group of coupled services | VM | Guest memory and OS maintenance |
| Application with several versioned components | Docker Compose inside a VM | Persistent data needs a recovery plan alongside the images |

For example, restoring a VM can roll back every application in it. If two applications must recover to different points in time, I want independent data exports or separate recovery boundaries. A container image alone cannot recover a database.

## Storage

The NAS uses a two-disk mirror with Btrfs above it. A mirror helps with disk failure. Deleting a file also deletes it from the mirrored view. I therefore treat backup retention and [restore testing](recovery.md) as separate decisions.

Separate hardware still shares household risks. This arrangement alone establishes neither off-site recovery nor continuous availability.
