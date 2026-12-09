# Mathematical attribution and source audit

**Revision I, 9 December 2026.** This record applies to both manuscripts. It identifies mathematical antecedents and overlap; it does not reconstruct the historical origin of every sentence or establish priority for a combination of methods.

## 1. Attribution by ingredient

| Ingredient | Primary source and location | Treatment in the revised manuscripts |
|---|---|---|
| Powers of defining functions giving bounded strictly plurisubharmonic exhaustions | Diederich–Fornæss (1977), Theorem 1 | Credited as the geometric starting point. This theorem does not itself impose index one or assert the claimed all-order conclusion. |
| Boundary characterization of the DF index | Liu (2019), Theorem 2.9 | Credited before the independently normalized signed-distance calculation. |
| D'Angelo-form formulation | Yum (2021), Theorem 1.1; reproduced in Liu–Straube, equation (8) | Credited as a reformulation. It is not attributed as the invention of the D'Angelo form itself. |
| Compactness on unit Levi-null vectors, followed by addition of a large Levi-form term | Liu–Straube (2025), Section 3, equations (8)–(13) | Explicitly recognized as antecedent material. Absence of constant Levi rank is not presented as a novelty of these manuscripts. |
| Self-bounded-gradient techniques | McNeal (2002); Harrington (2011), Remark 2.4 and subsequent construction | Both receive contextual attribution. The present normalization is computed in the proof. |
| Weights combined with normalized transverse commutators | Harrington (2011), Definitions 2.3–2.5 and regularity theorems | His additional quantitative hypotheses are retained in the comparison. |
| Weighted estimates for unweighted minimal solutions and projections by duality and a small correction | Harrington (2011), Lemma 3.2 and Proposition 3.4 | Recognized as a close method precedent; not described as an invention of the new presentation. |
| Integrated small-contraction criteria | Straube (2008), Theorem 1; Liu–Straube (2025), Proposition 1 | The respective uniform gradient and Levi-comparability assumptions remain explicit. |
| Leading characteristic commutator and its factor equal to the differentiation order | Harrington–Liu (2020), Lemmas 3.1–3.2; Liu–Straube, Lemmas 3–4 | Credited at the actual commutator calculation. The manuscript separately checks its chosen connection and normalization. |
| Weighted L² existence, minimal solutions, and duality | Hörmander (1965; book, Chapter IV) | The weighted L² version gives its own complete duality proof on the actual adjoint domain. These are classical tools. |
| Basic identity, density, and derivative recovery | Folland–Kohn (1972), Hörmander, Friedrichs (1944), Straube (2010) | Standard context is cited. The exact graph-core and weak recovery implementation is proved rather than inferred from a citation. |
| Closed Hilbert-complex setting | Brüning–Lesch (1992) | Framework credit only; the precise transported-domain claims are proved in the manuscript. |
| Canonical-solution reconstruction across metrics and the factorization of Nq | Çelik–Straube (2009), Section 2, equations (13)–(19) | Explicitly credited beside the formulas. Their paper itself cites earlier sources for the underlying canonical identities. |
| Same-order graph embedding / projection regularity | Straube (2025), Theorem 1.1 | Related background only. It does not replace the manuscript's transverse-power recovery with one fewer derivative of D. |
| Holomorphic extension from a complex hyperplane | Ohsawa–Takegoshi (1987); Berndtsson (1996), Theorem A and p. 1088 | Original theorem credited to OT; the nonsharp constant 4πR² credited to Berndtsson's proof. This comparison is not an input to the main Sobolev chain. |

## 2. Existing regularity results and their hypotheses

**Liu–Straube.** Theorem 1 gives exact regularity for degrees q ≥ q₀ under uniform comparability of q₀-sums of boundary Levi eigenvalues. Corollary 1 covers degree n−1 for n ≥ 2; Corollary 2 covers N₁ in dimension two. Both cases are expressly recognized in the revised introduction. The comparability assumption enters their integrated estimate, Proposition 1. The manuscripts do not apply that result after dropping its hypothesis.

**Harrington.** His DF-family criterion in Theorem 6.2 includes a quantitative growth condition, expressed there using the logarithmic defining multiplier and the factor √(1−η). The comparison does not assert that this condition follows automatically from the definition of index one. His earlier solution-correction lemma is cited independently as a method antecedent.

**Straube (2008).** The sufficient condition includes one uniform upper and lower boundary gradient bound for the defining-function family, as well as a compactness-type small-contraction estimate. Those normalizations matter. The present proof attempts a direct reciprocal transport argument instead of silently treating the cited criterion as hypothesis-free.

**Çelik–Straube.** The paper concerns metric independence of compactness and subelliptic order. It explicitly distinguishes these from general Sobolev regularity. Its projection and factorization identities can be used algebraically; equivalence of fixed L² norms does not itself transfer all-order Sobolev regularity.

## 3. What the L² and OT rewrite actually changes

The older presentation already uses weighted L² energy. The new version changes the construction and interpretation of the reference solution step, not the underlying target or the full geometric mechanism.

The new proof of the reference estimate uses curvature Bφ,j and obtains, for closed g,

\[
\|S_j g\|_\phi^2\le
\int_\Omega\langle B_{\phi,j}^{-1}g,g\rangle e^{-\phi}\,dV.
\]

It then proves the exact adjoint energy identity and tests the full weak defect on S* g. The resulting bounded factorization is required on every transported-domain input. A kernel-distance estimate alone is not substituted for it. No sharp inverse-curvature claim is made for arbitrary nonclosed inputs to the zero-extended canonical solution.

The OT theorem extends holomorphic trace data from a complex hypersurface. The real signed-distance variable used in the Neumann argument is not a holomorphic coordinate. The new appendix therefore gives a comparison, not a fictional application. Its product-domain norm calculation and monomial derivative calculation are elementary, and are not represented as a new extension theorem.

No exact antecedent for the entire reciprocal-resolvent/compression combination was identified in this targeted search. This non-discovery establishes neither originality nor validity. The manuscript makes no priority claim for that combination.

## 4. Primary source register

The bibliography in each `.tex` file is authoritative for the cited publication data. The principal sources used in the overlap review are:

1. K. Diederich and J. E. Fornæss, *Pseudoconvex domains: bounded strictly plurisubharmonic exhaustion functions*, Invent. Math. 39 (1977), no. 2, 129–141. [Publisher](https://link.springer.com/article/10.1007/BF01390105); [original scan](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0039/LOG_0011.pdf).
2. P. S. Harrington, *Global regularity for the ∂̄-Neumann operator and bounded plurisubharmonic exhaustion functions*, Adv. Math. 228 (2011), no. 4, 2522–2551. [DOI](https://doi.org/10.1016/j.aim.2011.07.008); [author preprint](https://www.esi.ac.at/preprints/esi2223.pdf).
3. B. Liu, *The Diederich–Fornæss index I: For domains of non-trivial index*, Adv. Math. 353 (2019), 776–801. [DOI](https://doi.org/10.1016/j.aim.2018.11.011); [author version](https://arxiv.org/abs/1701.00293).
4. J. Yum, *CR-invariance of the Steinness index*, Math. Z. 297 (2021), 1043–1056. [Publisher](https://link.springer.com/article/10.1007/s00209-020-02545-1).
5. E. J. Straube, *A sufficient condition for global regularity of the ∂̄-Neumann operator*, Adv. Math. 217 (2008), no. 3, 1072–1095. [DOI](https://doi.org/10.1016/j.aim.2007.08.003); [author version](https://arxiv.org/abs/math/0510354).
6. B. Liu and E. J. Straube, *Diederich–Fornæss index and global regularity in the ∂̄-Neumann problem: domains with comparable Levi eigenvalues*, Trans. Amer. Math. Soc. 378 (2025), no. 8, 5403–5421. [Versioned author full text](https://arxiv.org/html/2207.14197v5); [author publication list](https://people.tamu.edu/~e-straube/allpublications.html).
7. M. Çelik and E. J. Straube, *Observations regarding compactness in the ∂̄-Neumann problem*, Complex Var. Elliptic Equ. 54 (2009), nos. 3–4, 173–186. [DOI](https://doi.org/10.1080/17476930902759478); [author full text](https://arxiv.org/pdf/0806.3783).
8. P. S. Harrington and B. Liu, *The ∂̄-Neumann operator with Sobolev estimates up to a finite order*, Comm. Partial Differential Equations 45 (2020), no. 10, 1435–1450. [Publisher](https://www.tandfonline.com/doi/abs/10.1080/03605302.2020.1774899); [earlier author version, with an earlier title](https://arxiv.org/abs/1905.04238).
9. E. J. Straube, *Lectures on the L²-Sobolev Theory of the ∂̄-Neumann Problem*, EMS, Zürich, 2010. [Publisher](https://ems.press/books/esi/78).
10. E. J. Straube, *Sobolev regularity of the Bergman and Szegö projections in terms of ∂̄⊕∂̄* and ∂̄b⊕∂̄b⁎*, Proc. Amer. Math. Soc. 153 (2025), no. 4, 1669–1673. [Author full text](https://arxiv.org/pdf/2410.09996).
11. L. Hörmander, *L² estimates and existence theorems for the ∂̄ operator*, Acta Math. 113 (1965), 89–152. [Publisher](https://link.springer.com/article/10.1007/BF02391775). Also *An Introduction to Complex Analysis in Several Variables*, third revised edition, 1990: [primary book scan](https://www.math.ens.psl.eu/~benoist/refs/Hormander.pdf).
12. T. Ohsawa and K. Takegoshi, *On the extension of L² holomorphic functions*, Math. Z. 195 (1987), 197–204. [Publisher](https://link.springer.com/article/10.1007/BF01166457).
13. B. Berndtsson, *The extension theorem of Ohsawa–Takegoshi and the theorem of Donnelly–Fefferman*, Ann. Inst. Fourier 46 (1996), no. 4, 1083–1094. [Full original text](https://www.numdam.org/article/AIF_1996__46_4_1083_0.pdf); [DOI](https://doi.org/10.5802/aif.1541).

## 5. Reading and access limits

Full author texts were examined for Harrington, Liu, Straube (2008), Liu–Straube, Çelik–Straube, Harrington–Liu, and Straube (2025). The original DF scan was checked through its indexed primary OCR. Relevant Hörmander book pages and the full Berndtsson paper supplied the solution/extension comparison.

The original Yum proof was not retrieved. Its publisher record and the precise statement reproduced by Liu–Straube were checked. Straube's book metadata, front matter, and contents were accessible; exact lemma attributions were checked in Liu–Straube, while the corresponding full book chapters were not inspected. The 1987 OT publisher metadata was checked; the full primary proof used for the stated extension theorem and constant was Berndtsson (1996). Hörmander's 1965 publisher metadata was checked; its original full article was not separately read in this review.

McNeal's self-bounded-gradient attribution is supported by Harrington's explicit Remark 2.4 and bibliography; the McNeal original was not read here. Brüning–Lesch is used for framework attribution, not an uninspected theorem that closes the argument. The Liu–Straube journal citation is confirmed by its author's publication list; its DOI endpoint was not retrieved, so the manuscript uses the versioned author link.

These distinctions are recorded to avoid representing an abstract, metadata page, or later theorem reproduction as a full reading of the original proof. The audit does not allocate individual author contributions between Ke-kuk Chow and Bo Xiao, and makes no machine-verification claim.

