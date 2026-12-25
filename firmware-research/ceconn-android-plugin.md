# ceconn Android plugin configuration in two USB updates

The inspected configuration lists an Android plugin path and protocol
range. The PLUGIN block contains explicit enable flags for MTP, APPLE,
MSD and DUMMY. The Android flag is absent. Runtime defaults and Android
Auto support remain unverified.

## Evidence boundary

Static inspection covered `ceconn/etc/custom.conf` in the following
SWUP 0000244D payloads. Each archive was read in memory. Signature
authentication and execution were outside the review.

| Update | Inspected component versions |
|---|---|
| UPD07032 | 010.013.011, 110.005.011, 130.008.020 |
| UPD07041 | 110.005.011 |

The 110.005.011 version appears in both updates. All four observations
have the following settings in common.

```
# PLUGIN
MTP=YES
APPLE=YES
MSD=YES
DUMMY=YES
```

No `ANDROID=YES` line is present in either file. The adjacent path block
still lists a plugin path:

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
| Binary presence | All four inspected payloads contain the ELF file `ceconn/lib/ceconn/plugins/libAndroid_plugin.so.0.0.1` | Resolution of the configured path on an installed system remains open |
| Protocol range | Minimum 2, maximum 10 | The configuration alone leaves the protocol identity open |

## Next evidence

Compare the plugin's dynamic dependencies and exported symbols with the
[callback names in vmostAuxInUSB](aoap-symbols-vmostauxinusb.md). Record
the package version and distinguish imports from definitions.
