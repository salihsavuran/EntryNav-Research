# vmostAuxInUSB: compiled AOAP and MirrorLink/Terminal-Mode symbols

## Decision

The four UPD07032 multimedia variants contain AOAP-related callback
names and A4ATUI identifiers in `media/bin/vmostAuxInUSB`. These strings
suggest session handling and Terminal Mode support. Establishing protocol
coverage, activation and the link to the [ceconn plugin](ceconn-android-plugin.md)
requires further evidence.

## Evidence boundary

Offline inspection of `media/bin/vmostAuxInUSB` from UPD07032 (owner-held
official BMW update package). ELF 32-bit LSB executable, ARM EABI5, stripped,
interpreter `/lib/ld-linux.so.3`. The names below are search terms observed in the executable.
The review checked callback strings and C++ method names across multimedia
versions 010.013.011, 110.005.011, 130.008.020 and 130.009.020. Signature verification
and execution were outside the scope of this static inspection.

## What the binary establishes

| Area | Confirmed in this file | Limit or inference |
|---|---|---|
| AOAP session/data callbacks | `A4A_OpenSession_cb`, `A4A_CloseSession_cb`, `A4A_Read_cb`, `A4A_Write_cb`, `A4A_RegisterApp_cb`, `A4A_RegisterProtocol_cb`, `A4A_SetAccessoryModeStatus_cb`, `A4A_GetCaps_cb`, `A4A_GetState_cb` present as named strings | Presence of named callbacks is not a confirmation that they are wired into a running service, or into the `ceconn` plugin path |
| MirrorLink / Terminal Mode | `A4A_TUISetRotaryState_cb`, `A4A_TUISetRotaryOptions_cb`, `A4A_TUISetScreenInfo_cb`, `A4A_TUISetButtonState_cb`, `A4A_TUIGetCertificate_cb`, `A4A_TUISetTerminalState_cb`, `A4A_TUISetVBIData_cb` present | Consistent with Terminal Mode support. Implementation coverage and runtime availability remain open |
| C++ class structure | `CStbAuxiliaryInput::CA4ATUIOptions::getA4ATUIOptionType`, `CStbAuxiliaryInput::CA4ATUICertificate::setA4ATUICertificateData`, `CStbAuxiliaryInput::CA4ATUICertificate::setA4ATUICertificateID` demangled names present | Class names suggest related interfaces. Call paths remain open |
| Video/graphics dependency | No `libEGL.so`/`libGLESv2.so` in this binary's NEEDED list | In UPD07032 and UPD07052, only `Connectivity` among the two [compared programs](usb-graphics.md) lists both libraries directly. The rendering path remains open |
| Library dependencies | NEEDED includes `libceconn.so.0`, `libauxin-apple.so.1.6`, `libauxin-generic.so.0`, `libauxin-generic-dlt.so.0`, `libauxin-generic-proxies.so.0`, `libauxin-generic-language.so.0`, `libcodingdata.so.0`, MOST-bus libraries (`libvmost.so.1`, `libvmostcpp.so.1`, `libvmostclient.so.1`) | Apple and "generic" auxiliary-input handling are linked from the same process and the same `auxin-generic-*` library family; whether "generic" corresponds to the AOAP/Android path specifically is an inference, not a confirmed label from these strings alone |

## Next evidence and stop conditions

1. Check whether `libauxin-generic.so.0` itself exports or calls the `A4A_*`
   symbols, to establish whether `vmostAuxInUSB` or the library is the actual
   implementation owner.
2. Cross-reference `CODING_ADDON_PATH=/opt/ceconn/lib/ceconn/add-ons/libcodingdataproxy.so`
   from `ceconn/etc/custom.conf` against this binary's `libcodingdata.so.0`
   dependency -- same subsystem, unconfirmed whether same code.

Sources: UPD07032.bin (owner-held official BMW update package, offline
extraction). No firmware, keys or vehicle identifiers belong in this
repository.
