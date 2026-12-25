# Independent checks on ceconn and vmostAuxInUSB

@salihsavuran · EntryNavLab static analysis · Follow-up to
[Alpayhuzur’s PR #1](https://github.com/salihsavuran/EntryNav-Research/pull/1)

Read the original [ceconn configuration](ceconn-android-plugin.md) and
[AOAP and Terminal Mode findings](aoap-symbols-vmostauxinusb.md) alongside
these observations.

## Plugin and configuration

I inspected the 0000244D payloads in UPD07032 (010.013.011, 110.005.011
and 130.008.020) and UPD07041 (110.005.011). Each contains an ELF file
named `libAndroid_plugin.so.0.0.1`. The unversioned path in custom.conf
and the configured protocol range of 2–10 agree with the original report.
All four configurations omit ANDROID=YES. The installed path resolution
and the daemon's default behavior remain open.

## Callback evidence

In the four UPD07032 multimedia versions 010.013.011, 110.005.011,
130.008.020 and 130.009.020 I found all 16 callback names and three
C++ method names listed in the original article. My check searched the
bytes of media/bin/vmostAuxInUSB for those names. I interpret them as
evidence of related interfaces. Determining protocol coverage would
require tracing the relevant implementations and observing their behavior.

## Graphics dependencies

The original article associates both Connectivity and ConnStarter with
EGL/GLES2. In my [per-file comparison](usb-graphics.md), only Connectivity
lists libEGL.so and libGLESv2.so directly in DT_NEEDED in UPD07032 and
UPD07052. To compare results, record the exact SWUP version and use
`readelf -d` on each ELF separately. Transitive dependencies and libraries
opened dynamically are separate questions.
