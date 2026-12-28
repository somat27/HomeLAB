# Working on MaGo

MaGo is where I bring together the tools I use at home. Some parts are self-hosted applications. Others are small services I maintain around them.

## Media and subtitles

A request and a playable film are two different milestones. I check whether the request appears in the library, whether Jellyfin can play it and whether the preferred subtitle track is available.

In one library review, I kept an existing copy with European Portuguese subtitles when a replacement ranked lower. That decision is easy to miss if the only measure of success is whether an import finished.

I’ve also checked the request flow with a manual refresh. I still need to test the whole path without intervention before I can call it fully automatic.

## Catalogue, reader and alerts

The catalogue and reader are separate tools for browsing and reading. A subtitle worker handles background processing, and a media alert service handles notifications. I use Jellystat for viewing statistics.

A running container tells me that a process started. For the next check, I’d use a sample item and follow it from the catalogue to the reader, then verify that the expected notification arrives only once.

## What I would build next

I’d start with a small set of synthetic media records. One has the preferred subtitle track, one has a better video stream and one has both. A regression test should make the trade-off explicit before a change affects the library.

[Back to the lab](../README.md)
