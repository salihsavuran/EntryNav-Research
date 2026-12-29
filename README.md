# EntryNav Research

[Open the searchable hardware atlas](https://salihsavuran.github.io/EntryNav-Research/)

An independent community project comparing first-generation BMW EntryNav units.
Start with the [hardware table](hardware-database/README.md), [update analysis](firmware-research/usb-graphics.md) or [research questions](knowledge-base/README.md).

Collaborators may merge their own research pull requests. See the [contribution guide](CONTRIBUTING.md) for authorship and review.

## Contribute a unit

Copy a JSON record under hardware-database to a unique filename. Use one
record per observation and preserve leading zeros. Supply the chassis, ECU
label, navigation option, HWEL, BTLD, all known SWFL IDs and versions, a
short evidence note and public source links. Use Unknown for unconfirmed
navigation. Leave out unknown packages. Do not infer a role from a nearby ID.

Run `python3 build.py` and `node test_site.js` with Python 3.10+ and include the regenerated table
and docs/index.html in your pull request. Open docs/index.html locally to
preview it. Review sources, privacy and generated changes before merging. To contribute without Git, post a sanitized row in an issue.

## Editorial policy

Separate observations on physical units from static updates, simulations
and hypotheses. Credit the contributor and link primary evidence. Only
submit material you can share publicly. No VINs, serials, raw exports,
screenshots with personal information, credentials, firmware or binaries.
For corrections cite the record and evidence. This project is independent
of BMW. Emulator development lives at [EntryNavLab](https://github.com/salihsavuran/EntryNavLab).

## Licensing

- **Software** — [MIT](LICENSE) covers build.py, test_site.js and the website template, including its scripts and styles. Keep the copyright and permission notice when redistributing the software.
- **Research and data** — Original project Markdown and hardware records are licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) ([legal terms](https://creativecommons.org/licenses/by/4.0/legalcode.en)), subject to the exceptions below. Credit the named authors, link to the source and license, retain supplied notices and indicate changes. Commercial reuse is allowed.

### Exceptions

No license is granted here for these earlier contributions pending permission from their authors.

- [AOAP symbol research](firmware-research/aoap-symbols-vmostauxinusb.md)
- [ceconn Android plugin research](firmware-research/ceconn-android-plugin.md)
- [F20 130.008 record](hardware-database/F20-130008.json) and its accompanying contributor notes

The generated atlas and hardware table preserve each component's terms, including these exceptions. Third-party excerpts, linked materials, logos and proprietary software retain their own terms. No rights in BMW firmware are granted. Facts that are free to use remain free to use.
