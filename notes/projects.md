# MaGo Media

[Homelab](../README.md) / Projects

Jellyfin is where I watch films and series. MaGo Media is everything around it, from requesting a title to deciding whether a subtitle file is safe to replace.

## From request to playback

![Library workflow with request, selection, download, import, playback, subtitles and statistics.](../assets/media.png)

1. **Request.** Seerr routes a film to Radarr or a series to Sonarr. Prowlarr manages the indexers those applications use.
2. **Select and import.** The library manager sends a job to qBittorrent, tracks completion and imports the result. A completed download can still fail the import rules. In one review I kept a copy with European Portuguese subtitles because the proposed replacement ranked lower.
3. **Discover.** Jellyfin scans the library. Seerr also needs to learn that the title is available. If a request looks stuck, I check the import, the library entry and the request status separately.
4. **Play.** Jellyfin serves the file or transcodes it for the client. Jellystat collects playback statistics. The statistics service is outside the playback path.

The arrows describe responsibilities and handoffs. They omit network routes, storage paths and credentials.

## Portuguese subtitles

A new video can arrive while a translation is running. Publishing the old subtitles against the replacement could leave every line out of sync. My worker checks the source again immediately before writing.

![A Portuguese track takes priority. Translation is published only after the video and timecodes pass validation.](../assets/subtitles.png)

### Search before translating

The worker checks Jellyfin and local subtitle files for a full Portuguese track. It distinguishes its own generated file from an existing track. When a search is due, it uses a verified Bazarr record to try Portuguese and then Brazilian Portuguese, refreshing the library after each attempt. Either can satisfy the check. European Portuguese is my preference, not a guarantee about every track.

### Write without replacing someone else’s work

- **Source.** Translation needs usable text cues. The worker can parse SRT and ASS text. It caches translation work and rejects empty or malformed results.
- **Timing.** It renders an SRT, reads it back and compares every start and end time with the original cues. This checks timing preservation, not translation quality.
- **Concurrent changes.** It rechecks the video’s file identity, size, modification time and library path. It also checks for a Portuguese track that arrived during translation.
- **Publication.** It creates a separate file labelled as an automatic PT-PT translation, without overwriting an existing file, then asks Jellyfin to refresh.
- **Retirement.** When a qualifying track becomes available, the worker removes its generated copy only if the recorded path and content digest still match a regular, non-symlink file. An edited copy stays in place.

## What I verified

| Evidence | Scope |
| --- | --- |
| Earlier film request | One request reached import and appeared in Jellyfin and Seerr after a manual library scan and sync. Automatic discovery latency remains unmeasured. |
| Earlier playback check | Two short HLS samples used Intel Quick Sync for H.264 encoding. One segment was decoded successfully. This leaves long sessions, remote bandwidth and HDR untested. |
| Read-only NAS review | Process names and service definitions identified the media components. I inspected the subtitle worker referenced by the service definition. I did not trigger a translation, change the library or replay a request. |

## Other MaGo services

Catalogue maintenance, reading, media alerts and viewing statistics have separate jobs. The catalogue code includes routines for preserving metadata and restoring watched state. I keep those tasks out of the main request diagram because they have different success criteria.

## Next experiment

Use a synthetic clip and a small subtitle fixture. Change the video while translation is in progress, introduce a Portuguese track in a second run, then edit a generated file before cleanup. Check that the stale translation is withheld, the new track wins and the edited file survives.
