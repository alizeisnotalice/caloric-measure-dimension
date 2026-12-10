# Build and reproduce

## Build the paper

From the checkout, use TeX Live with `latexmk`, or import [the four TeX files](paper/) into Overleaf and select `main.tex` as the main document.

```sh
cd paper
latexmk -pdf -halt-on-error -outdir=build main.tex
```

This produces `paper/build/main.pdf`; the release PDF is [paper/paper.pdf](paper/paper.pdf).

## Replay the two headline calculations

Run these commands from the repository root in a POSIX shell. The virtual environment keeps the pinned [Python dependencies](requirements.txt) separate from the system Python.

```sh
python3 -m venv .build/replay-venv
. .build/replay-venv/bin/activate
python -m pip install -r requirements.txt
python -B supplement/computation/short-spacing.py
python -B supplement/computation/contact-jacobian.py
```

| Script | Expected output | Verification scope |
| --- | --- | --- |
| [Short-spacing](supplement/computation/short-spacing.py) | [Recorded output](supplement/computation/short-spacing-output.txt) | Directed rational and interval quadratures, transfer-error and power-loss margins, and the explicit dimension and mass constants. |
| [Contact Jacobian](supplement/computation/contact-jacobian.py) | [Recorded output](supplement/computation/contact-jacobian-output.txt) | Exact determinant and trace checks on 72 examples and the final deficit arithmetic, not the general contact-map proof. |

The scripts do not replay the continuum or stopping-time arguments. Follow the [proof roadmap](blueprint/README.md) for those steps.

## Provenance

The originating research revision is [66062a6a](https://github.com/alizeisnotalice/Math-Research-2/tree/66062a6a5ae70b9b5c4434125dd8c449e3b512ac/caloric-measure-dimension) (access may be restricted). The build and replay above use only this checkout and the listed dependencies.

## Revised results

See the [revision supplement](supplement/revision/README.md) for the new checkers and their scopes. The commands above reproduce checks for the original version; the revised headline lower bound uses the shorter-renewal checker.
