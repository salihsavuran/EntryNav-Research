# Why UPD07041 differs from other USB updates

An update can replace only a subset of a system. Check the ELF object's
dynamic section before attributing a dependency to the entire package.

| BMW update | Connectivity directly needs EGL and GLES2 | ConnStarter directly needs EGL and GLES2 |
|---|---|---|
| UPD07032 | Yes, in three inspected payloads | No |
| UPD07041 | Executable absent | Executable absent |
| UPD07044 | Yes | No |
| UPD07052 | Yes | No |

These observations come from the EntryNavLab static catalog. To reproduce
on an authorized local copy, identify the SWUP package in the SWIP manifest,
record its version and SHA-256, then examine DT_NEEDED with readelf -d
on each ELF under conn/Connectivity in an isolated offline environment.
Check for libEGL.so and libGLESv2.so separately. Indirect and runtime-loaded
libraries require different evidence.

[Alpayhuzur’s archive check](https://github.com/JayJay3071/nbt-android-auto/issues/68#issuecomment-8072223223)
identifies SWUP_00001E45_110_005_030.bin in UPD07041. Its connectivity
payload contains a label and three WiCoME service libraries. This explains
the absent executables. The separate ConnStarter attribution in that
discussion remains open for comparison of exact versions and direct versus
transitive dependencies. None of these observations proves an HMI boot.

[Primary discussion and F20 metadata](https://github.com/JayJay3071/nbt-android-auto/issues/68#issuecomment-8066081183)
