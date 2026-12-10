# A uniform dimension gap and a supercritical example for caloric exit measure

This research manuscript studies finite Brownian first-exit laws from arbitrary open space-time sets. In every space dimension \(n\ge 1\) it gives
\[
 n+1+\frac{1}{11655}<d_{\mathrm{cal},n}\le n+\frac{4}{3}.
\]
Here \(d_{\mathrm{cal},n}\) is the supremum of the upper parabolic Hausdorff dimension of the finite first-exit law. The upper bound uses a space-time contact argument. The lower bound comes from an intermittent Cantor obstacle with a fixed pole and a deterministic deadline.

[Read the paper (PDF)](paper/paper.pdf) · [LaTeX source](paper/main.tex) · [Proof supplement](supplement/README.md)

## Build and reproduce

Build the PDF with TeX Live or import the two source files in [paper](paper/) into Overleaf. The manuscript uses the AMS article layout based on the [official Transactions of the AMS template](https://www.overleaf.com/latex/templates/latex-template-for-the-transactions-of-the-american-mathematical-society-tran/npwzfcrcktjz).

~~~sh
cd paper
latexmk -pdf -halt-on-error -outdir=build main.tex
~~~

To reproduce the two main calculations, run from the repository root with Python 3 and the pinned dependencies in an active virtual environment.

~~~sh
python -m pip install -r requirements.txt
python -B supplement/computation/short-spacing.py
python -B supplement/computation/contact-jacobian.py
~~~

The recorded output is in the supplement. The scripts certify the numerical inequalities for the lower bound and check the contact-map Jacobian algebra. The continuum and stopping-time arguments are given in the paper and the linked proof supplement.

The source results and supplementary proofs are based on the caloric-measure-dimension project at [source revision 66062a6a](https://github.com/alizeisnotalice/Math-Research-2/tree/66062a6a5ae70b9b5c4434125dd8c449e3b512ac/caloric-measure-dimension). The optimal dimension gap remains open.
