# Numerical audit methods

Run only in a disposable copy of the 2I review. These scripts overwrite calculation reports in the current working directory. They never write PCB or schematic files. The JSON geometry inputs were extracted from the board using KiCad 10's local Python bindings. Their coordinates are in mm. They are internal numerical inputs, not manufacturing data.

Copy the files in this folder to that copy's project root. Python 3 with NumPy, SciPy and Shapely 2 is required for field and geometry calculations. Run analysis_i.py for power, SOA, eFuse, thermal and ripple tables. Run field.py for the reference microstrip, mesh.py for PathDrop.csv, then cuts.py for Sections.csv. The mesh solve can use significant RAM. Check for any missing nets after a solve. The numerical assumptions and limitations are described in Power.md, HotSOA.md and reports/Layout_Review.md.
