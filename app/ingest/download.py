"""Fetch the raw dataset files: PrimeKG and the STaRK-Prime benchmark.

This will download the files into the data folder named in settings, skip any
file that is already present, show a progress bar for the large edge file and
check that nothing arrived empty or cut short. It is its own step so that the
slow, network-dependent part can be re-run on its own and costs nothing the
second time.
"""
