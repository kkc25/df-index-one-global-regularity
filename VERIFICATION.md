# Verification record

**Revision I, 9 December 2026.**

## Artifact checks

- Both manuscripts use AMS amsart and the supplied author order and affiliations.
- Each .tex is standalone. The prior local compilation ran two pdfLaTeX passes with shell escape disabled.
- verification/latex_build.json records original source/PDF hashes, pass exit codes, page counts, reference resolution and overfull-box findings. It is the prior local build record, not a claim that the PDF binaries are present in this repository.
- verification/source_comparison.json records the preservation of the original proof-environment bodies in the previous-method version.
- The weighted L² version adds the inverse-curvature estimate, the weak minimal-correction lemma, the elementary product extension comparison, and a Riesz-duality construction of the reference solutions. The OT theorem is attributed as a classical theorem.

## Mathematical review

Scoped readings checked the signed-distance Schur calculation and its multiplier-independent error, the weight gluing and order of choices, the characteristic coefficient, the two-scale/resolvent identities, weak pairing through graph cores, the compression homotopy, reciprocal adjoint domains, canonical-solution factorization and full exterior-algebra Sobolev recovery.

The new fragments were checked for the inner-product convention, Riesz functional, full adjoint-domain tests, curvature degree factor and closed-data restriction. No concrete error was identified in those scoped readings. This is not a proof certificate or external referee report.

The manuscript does not claim that weak correction automatically implies a strong L² differential right-hand side, or that small kernel corrections alone bound the conjugated inverse.

## Lean status

The related formal target is DF.MainTarget.MainConjecture. No theorem inhabiting this proposition is supplied by the available source project.

The inherited verification run stopped at the pinned-dependency preflight before running the build, recursive axiom audit or exact main-target gate. Its status was PINNED_DEPENDENCIES_UNAVAILABLE, with lake_commands_started: false and main_theorem_verified: false. No new Lean verification was run for this two-manuscript revision. No Lean compilation or main-theorem certificate is claimed.

## Repository transfer status

The two original LaTeX sources and CREDIT.md have matching Git blob SHA-1 values against the prepared local files. The binary PDFs have not been transferred by this commit. The recorded PDF build hashes allow the original binaries to be checked when uploaded.
