# EntryNav1 emulator comparison · 29 December 2026

[Coordination and evidence](https://github.com/salihsavuran/EntryNav-Research/issues/4) · [Hardware records](../hardware-database/README.md)

## What reproduced

Using [Alp’s adapter at 1b9b997](https://github.com/alpgucuk/entrynav1-surface-adapter/tree/1b9b997f829c0d7c357d66865480ce3e8e3ed9e3), we sent five synthetic 800×480 RGBA frames through the external plug-in. The local sink preserved every byte. The combined hash was `99770828870d5d34`. The updated build worked without our previous POSIX macro workaround and rejected an incomplete frame. Separate ARM GLES2 software replay preserved the five images.

We compared our conversion against [coldos96’s layout hashes](https://github.com/salihsavuran/EntryNav-Research/issues/4#issuecomment-8176621503) and [visible RGB reference](https://github.com/salihsavuran/EntryNav-Research/issues/4#issuecomment-8178741374).

| Bytes per row | Top-down storage | Bottom-up storage |
| --- | --- | --- |
| 3200 | Match | Match |
| 3264 | Match | Match |

Each match covers the complete five-frame storage digest (B,G,R,0 with 0xA5 padding where present). After restoring top-down order and stripping padding and X, the visible RGB SHA-256 was identical in all four cases.

```
acaa25f99f968de40f0047e9826723baeeab39f4ca9ea04c38d9ca16df8a3723
```

These are synthetic layouts. Actual guest pitch, channel masks and offsets still need measurement. The next comparison needs an authorized guest-side test surface and a local capture of the same pattern. Share only the geometry, hashes and mismatch counts.

## Evidence still needed

- [cemck reports a stock menu running in a guest](https://github.com/mahmoodali-01/entrynav1-carplay/issues/2#issuecomment-8120793801). Independent reproduction of Multimedia → Radio remains open. A synthetic menu index change does not establish that result.
- [The 2017 MINI F55 reported by coldos96](https://github.com/salihsavuran/EntryNav-Research/issues/4#issuecomment-8160675970) has HWEL 1705. Its 17 reported SWFL IDs also appear in the F48 inventory. The F48 additionally lists 2468. Both ROUTE records list 225E and 225F. The F20 non-nav records list 225D and 225F. Roles and cross-version compatibility remain unverified.
- [Mathis’s separate MINI F55 prototype](https://github.com/mathisverleye02-arch/MINI-EntryNav1-CarPlay/tree/bf2d173f567355c625e9858d88c35710d637e9ee) targets HWEL 19F7. Its author reports an iPhone connection reaching a certificate request. Projection was not demonstrated. Our review was static only.

## Useful test ideas from the MINI prototype

In the [plan-a source tree](https://github.com/mathisverleye02-arch/MINI-EntryNav1-CarPlay/tree/bf2d173f567355c625e9858d88c35710d637e9ee/EntryNav-CarPlay/plan-a), map-state.h checks command order and timestamps before accepting rotary events. carplay-video-lab.h counts synthetic video and audio blocks and checks shutdown. test-rtsp-stream.c exercises framing over local socket pairs. A useful next test would tie each accepted controller event to a displayed frame and check that stale events cannot change the selection. No code imported. The project declares GPL-3.0-only.
