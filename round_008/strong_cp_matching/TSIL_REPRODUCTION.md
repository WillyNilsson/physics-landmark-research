# Rebuilding the independent master-integral fixtures

The regular Python verifier compares its master functions against the actual
recorded TSIL outputs in tsil_master_audit.json. It runs offline and does not
recompile TSIL during CI. The recorded outputs were produced from the authors'
official TSIL 1.45 distribution:

https://www.niu.edu/spmartin/tsil/tsil-1.45.tar.gz

The downloaded archive SHA256 was:

420e389af9a77edcc373b88893bf13c9dddfea1d760219dc9a932f28ea0d5d24

To repeat the independent C calculation, obtain that archive and check its hash,
extract it, and copy this directory's tsil_fixture_driver.c into the extracted
TSIL source directory. Build the library and driver there:

    make -j3 libtsil.a
    gcc -O2 -DTSIL_SIZE_LONG tsil_fixture_driver.c -L. -ltsil -lm -o tsil_fixture_driver

The historical build command in the JSON used the filename benchmark_audit.c
for this same driver. The published filename is tsil_fixture_driver.c.

For each fixture, pass its kind, squared masses in their recorded order, and
its squared renormalization scale. Examples are:

    ./tsil_fixture_driver I 1 2 3 7
    ./tsil_fixture_driver U 1 2 3 4 7
    ./tsil_fixture_driver M 1 2 3 4 5 7

The first output is the success flag; the next two are the real and imaginary
parts. The finite M master is independent of the scale argument, which the
driver consequently does not use for M. Repeat for all thirteen records and
compare at their individual tolerances.

This uses C long double. Platform implementations can differ in precision.
The tolerances are for the recorded moderately conditioned master checks,
including the stated hierarchical examples. They do not certify the complete
tiny flavor sum at long-double precision. That sum is separately repeated at
50, 80 and 110 decimal digits in the Python verifier.

TSIL is third-party software with its own authorship and distribution terms.
Its source is linked, not redistributed in this repository.
