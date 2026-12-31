# Checking the worst branch

Run the [check script](check.py) from the repository root. Use Python 3.11 through 3.13
with the pinned NumPy release, or an existing compatible NumPy installation. Keep Python
assertions enabled.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

## Independent calculation

For six choices of the Schmidt amplitude ratio, the script builds the square roots of
both effects at each setting and evaluates all sixteen combinations. It extracts concurrence
from singular values of the normalized branch matrix. A second calculation removes the
isotropic floor and detects the loss of entanglement despite a positive CHSH excess.
The public test enumerates earlier win and loss patterns up to eight rounds. Within
each parity the two signs have equal likelihood.

## Expected output

```text
0.1 1.833225 0.011221
0.08 1.947948 0.011181
0.03 2.249296 0.011121
0.01 2.375611 0.011112
0.001 2.433524 0.011111
0.0001 2.439352 0.011111
all short public histories checked and rank-one variant rejected
```

Rows give the Schmidt amplitude ratio, the excess divided by its square, and the smallest
concurrence retention fraction. The required bounds are one and 1/128. The last digits
may vary slightly because tiny excesses involve subtracting two nearly equal numbers.
The analytic proof controls the full interval and arbitrary histories.

[Scientific overview](../science/README.md) · [Learning map](../learning/README.md)
· [Main page](../README.md)
