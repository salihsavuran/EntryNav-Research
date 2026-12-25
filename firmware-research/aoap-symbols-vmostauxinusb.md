# vmostAuxInUSB: compiled AOAP and MirrorLink/Terminal-Mode symbols

## Decision

The multimedia payload of UPD07032 ships a binary, `media/bin/vmostAuxInUSB`,
whose string table contains named AOAP protocol callbacks and MirrorLink/
Terminal-Mode (A4ATUI) symbols. This is stronger than a configuration
reference: it shows compiled code implementing these protocols, separate
from the EGL/GLES2-linked `Connectivity`/`ConnStarter` executables discussed
elsewhere in this project. It does not establish that the AOAP path is
reachable from the `ceconn` plugin (`ANDROID=YES` unset -- see
[ceconn-android-plugin.md](ceconn-android-plugin.md)), nor that any of this
runs or is enabled on a given unit.

## Evidence boundary

Offline inspection of `media/bin/vmostAuxInUSB` from UPD07032 (owner-held
official BMW update package). ELF 32-bit LSB executable, ARM EABI5, stripped,
interpreter `/lib/ld-linux.so.3`. Symbol names come from the string table
(the binary is stripped of its symbol table proper); demangled C++ names
below are quoted verbatim from strings output, not reconstructed. No
signature authentication performed, nothing mounted, installed or executed.

## What the binary establishes

| Area | Confirmed in this file | Limit or inference |
|---|---|---|
| AOAP session/data callbacks | `A4A_OpenSession_cb`, `A4A_CloseSession_cb`, `A4A_Read_cb`, `A4A_Write_cb`, `A4A_RegisterApp_cb`, `A4A_RegisterProtocol_cb`, `A4A_SetAccessoryModeStatus_cb`, `A4A_GetCaps_cb`, `A4A_GetState_cb` present as named strings | Presence of named callbacks is not a confirmation that they are wired into a running service, or into the `ceconn` plugin path |
| MirrorLink / Terminal Mode | `A4A_TUISetRotaryState_cb`, `A4A_TUISetRotaryOptions_cb`, `A4A_TUISetScreenInfo_cb`, `A4A_TUISetButtonState_cb`, `A4A_TUIGetCertificate_cb`, `A4A_TUISetTerminalState_cb`, `A4A_TUISetVBIData_cb` present | Confirms a Terminal-Mode implementation exists in this binary; does not confirm it is reachable, licensed, or active on a given unit |
| C++ class structure | `CStbAuxiliaryInput::CA4ATUIOptions::getA4ATUIOptionType`, `CStbAuxiliaryInput::CA4ATUICertificate::setA4ATUICertificateData`, `CStbAuxiliaryInput::CA4ATUICertificate::setA4ATUICertificateID` demangled names present | One class family (`CStbAuxiliaryInput`) handles both the AOAP and the A4ATUI symbol groups in this binary; this is a namespacing observation, not proof of a specific execution path |
| Video/graphics dependency | No `libEGL.so`/`libGLESv2.so` in this binary's NEEDED list | This process is distinct from `Connectivity`/`ConnStarter` (which do carry the EGL/GLES2 dependency in UPD07032/UPD07052 -- see [usb-graphics.md](usb-graphics.md)); a separate decode/render path, if any, is not established here |
| Library dependencies | NEEDED includes `libceconn.so.0`, `libauxin-apple.so.1.6`, `libauxin-generic.so.0`, `libauxin-generic-dlt.so.0`, `libauxin-generic-proxies.so.0`, `libauxin-generic-language.so.0`, `libcodingdata.so.0`, MOST-bus libraries (`libvmost.so.1`, `libvmostcpp.so.1`, `libvmostclient.so.1`) | Apple and "generic" auxiliary-input handling are linked from the same process and the same `auxin-generic-*` library family; whether "generic" corresponds to the AOAP/Android path specifically is an inference, not a confirmed label from these strings alone |

## Next evidence and stop conditions

1. Check whether `libauxin-generic.so.0` itself exports or calls the `A4A_*`
   symbols, to establish whether `vmostAuxInUSB` or the library is the actual
   implementation owner.
2. Cross-reference `CODING_ADDON_PATH=/opt/ceconn/lib/ceconn/add-ons/libcodingdataproxy.so`
   from `ceconn/etc/custom.conf` against this binary's `libcodingdata.so.0`
   dependency -- same subsystem, unconfirmed whether same code.
3. No live testing is implied or recommended by this note. Any attempt to
   exercise this path on real hardware should go through the same
   recovery/risk evaluation already flagged for the `ANDROID=YES` toggle.

Sources: UPD07032.bin (owner-held official BMW update package, offline
extraction). No firmware, keys or vehicle identifiers belong in this
repository.
