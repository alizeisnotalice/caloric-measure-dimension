# Revised manuscript: extra proofs and certificates

This directory contains the supporting analytic notes and finite certificates for the manuscript revision.

- Theorem 2(1): [shorter spacing and signed renewal calculation](proofs/shorter-renewal.md), [first-ancestor transfer](proofs/first-ancestor-loss.md), [terminal Frostman construction](proofs/critical-gauge-screen.md).
- Theorem 2(2): [periodic all-pole screen](proofs/periodic-all-poles.md), [bounded construction](proofs/bounded-all-poles.md), and [Perron comparison](proofs/regular-extremizer.md). These parameters differ from those in Theorem 2(1).
- Theorem 3 and Theorem 4: the manuscript contains the contact-map calculation and time-regular proof. The latter uses the local \(L^p\) assumption; it is not a replacement for the unconditional upper bound.
- Packing: [construction and auxiliary estimates](proofs/packing-extreme-exit.md).

To replay the new finite checks, install the pinned requirements in the repository root, then run:

    python3 -B supplement/revision/computation/shorter-renewal.py
    python3 -B supplement/revision/computation/bounded-all-poles.py
    python3 -B supplement/revision/computation/packing-extreme-exit.py

The numerical and exact rational checks do not replace the analytic proofs. The included notes preserve the terminology of the original working proofs.
