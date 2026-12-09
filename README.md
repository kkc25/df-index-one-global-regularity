# Diederich–Fornæss index one and global regularity

**Ke-kuk Chow and Bo Xiao — two analytic presentations, 9 December 2026.**

This repository contains two AMS-formatted research manuscripts presenting the same proposed analytic argument. The new presentation makes the weighted minimal-solution and weak-duality steps explicit. It does not claim that Ohsawa–Takegoshi extension replaces the boundary and commutator estimates.

## Manuscripts

| Version | Self-contained LaTeX source | Content |
|---|---|---|
| Previous analytic method, with corrected credit | [old_method.tex](papers/old_method.tex) | Retains the previous proof bodies; updates the literature discussion and citations. |
| Weighted L² formulation | [l2_method.tex](papers/l2_method.tex) | Uses Hörmander inverse-curvature estimates and Riesz duality, includes the weak correction lemma, reciprocal transport and Sobolev recovery arguments, and an independent OT comparison appendix. |

Both versions concern the original unweighted Neumann inverse in every positive form degree and every nonnegative real isotropic Sobolev order under the stated smooth pseudoconvexity and DF index-one hypotheses. The versions share the geometric, reciprocal-resolvent and Sobolev-recovery mechanism; they are not two independent proofs.

## PDF files

The original 30-page and 33-page PDFs were compiled locally. The binary transfer interface was unavailable for this commit, so the original PDFs have not yet been committed. Their intended locations are `papers/old_method.pdf` and `papers/l2_method.pdf`. The original checksums are recorded in the build record.

## Attribution and verification

See [CREDIT.md](CREDIT.md) for mathematical antecedents, theorem scopes, and access limitations; see [VERIFICATION.md](VERIFICATION.md) for the scope of the checks.

**The main theorem has not been verified in Lean.** The related formal target is `DF.MainTarget.MainConjecture`; the available Lean project supplies no theorem inhabiting that proposition. No new completed Lean development is claimed by this revision. Successful PDF compilation and scoped analytic checks do not constitute a mathematical proof certificate. The manuscript is for review.

## Build

With Python 3 and an existing TeX installation containing amsart, amsmath, amssymb, geometry, and hyperref:

    python3 build.py

This runs two pdfLaTeX passes for each manuscript, copies the generated PDFs into papers/, and records the result in verification/latex_build.json. It downloads no packages and disables shell escape. Each source is also independently compilable using pdfLaTeX twice.

## Authors

**Ke-kuk Chow** — kekukchow@amss.ac.cn

- School of Mathematical Sciences, University of Chinese Academy of Sciences
- Academy of Mathematics and Systems Science, Chinese Academy of Sciences

**Bo Xiao** — xb1994@amss.ac.cn

- School of Mathematical Sciences, University of Chinese Academy of Sciences

The author order and affiliations follow the supplied author information. No individual contribution allocation, funding statement, corresponding-author designation, or publication acceptance is asserted.
