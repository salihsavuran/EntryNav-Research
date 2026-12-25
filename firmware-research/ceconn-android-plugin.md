# ceconn Android plugin: referenced and configured, not enabled

## Decision

Across two independently-sourced official update packages, the connectivity
daemon's Android plugin is referenced by path and has its protocol version
range configured, but is not turned on by the same enable flag that activates
the MTP, Apple and mass-storage plugins. This is a configuration observation,
not a protocol result: it does not establish that setting the flag would
produce a working Android Auto session.

## Evidence boundary

Offline inspection of two owner-held official BMW update packages: UPD07032
(multimedia/connectivity update, 130.x/2017 branch) and UPD07041
(multimedia/connectivity update, 110.x/2018 branch). The file examined in
both is `ceconn/etc/custom.conf`, extracted from each package's ceconn
member. No BMW signature authentication was performed. No archive contents
were mounted, installed or executed.

## What the files establish

Both `custom.conf` files are identical in the relevant sections, despite
belonging to different SWFL version families:

```
# PLUGIN
MTP=YES
APPLE=YES
MSD=YES
DUMMY=YES
```

No `ANDROID=YES` line is present in either file. The adjacent path block
still lists a resolvable plugin path:

```
# PLUGIN PATH
ANDROID_PATH=/opt/ceconn/lib/ceconn/plugins/libAndroid_plugin.so
```

and a separate section further down configures the plugin's protocol range
even though its enable flag is absent:

```
# ANDROID
MIN_VERSION_PROTOCOL=2
MAX_VERSION_PROTOCOL=10
MD5_SUM=NO
```

| Area | Confirmed in these two samples | Limit or inference |
|---|---|---|
| Enablement | `ANDROID_PATH` is defined and a protocol version range (2-10) is configured | No `ANDROID=YES` in the PLUGIN block that activates MTP/APPLE/MSD/DUMMY |
| Binary presence | Not checked in this pass | Whether `libAndroid_plugin.so` exists as a file in these packages, versus only being referenced by path, is unverified |
| Cross-version consistency | Two different SWFL/version families (130.x/2017, 110.x/2018) carry byte-identical PLUGIN and ANDROID blocks | Does not establish BMW's intent, a known toggle mechanism, or runtime behavior if the flag were set |
| Protocol range | `MIN_VERSION_PROTOCOL=2` / `MAX_VERSION_PROTOCOL=10` | This numbers a version range in the plugin's own config; it is not independently cross-checked against any public AOAP specification here |

## Next evidence and stop conditions

1. Confirm whether `libAndroid_plugin.so` exists as an actual file in these
   packages' extracted trees, not only as a configured path.
2. If present, static-analyze its ELF dependencies and exported symbols the
   same way `Connectivity`/`ConnStarter` were checked elsewhere in this
   project, without executing it.
3. Toggling `ANDROID=YES` is a live-system configuration change on real
   hardware. Evaluate integrity-check and recovery risk before attempting it
   -- this unit's firmware carries a signed hash database (FIS) that may
   flag or revert an unexpected config change, and a bad flip could leave
   the connectivity daemon in an inconsistent state until investigated.

Sources: UPD07032.bin, UPD07041.bin (owner-held official BMW update
packages, offline extraction). No firmware, keys or vehicle identifiers
belong in this repository.
