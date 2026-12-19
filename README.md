# Proof of the Balanced-Maximizer Conjecture

**Author:** Boyuan Ji (计博远), undergraduate student at China Agricultural University.

A complete elementary proof of the open recurrence step in the discussion of [MathOverflow question 491202](https://mathoverflow.net/questions/491202/optimal-permutation-for-maximizing-sum-of-minimum-absolute-differences), together with dependency-free computational checks.

> **Result.** The maximum is always attained at the balanced index \(k=\lceil i/2\rceil\), and the recurrence has the explicit popcount-sum solution \(x_i=B(i)\).
>
> **Scope.** This proves the remaining recurrence conjecture stated in the source discussion. The reduction from the original permutation problem to that recurrence is taken from the cited discussion and is not independently re-derived here.

[中文说明](README.zh-CN.md) · [Full proof](docs/proof.md) · [Source and status](docs/source-and-status.md) · [LaTeX note](paper/main.tex) · [PDF](paper/main.pdf)

## The conjecture

Let \(x_0=0\), \(x_1=1\), and, for \(i\ge2\),

\[
x_i=\max_{1\le k\le\lfloor(i+1)/2\rfloor}
\left\{k+x_{k-1}+x_{i-k}\right\}.
\]

The source discussion asks whether the maximum is always attained at

\[
k=\left\lfloor\frac{i+1}{2}\right\rfloor
=\left\lceil\frac{i}{2}\right\rceil.
\]

## Theorem

Yes. Moreover, if \(s_2(r)\) is the number of ones in the binary expansion of \(r\), and

\[
B(n)=\sum_{r=0}^{n}s_2(r),\qquad B(-1)=0,
\]

then

\[
\boxed{x_i=B(i)\quad(i\ge0).}
\]

For \(i\ge2\), the balanced index attains the maximum; other indices may tie with it.

The first values are

| \(i\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| \(x_i=B(i)\) | 0 | 1 | 2 | 4 | 5 | 7 | 9 | 12 | 13 | 15 | 17 |

## The key inequality

Define

\[
D(a,b)=B(a+b+1)-B(a)-B(b).
\]

The proof establishes the symmetric inequality

\[
\boxed{D(a,b)\ge\min(a,b)+1\qquad(a,b\ge0).}
\]

It follows by strong induction on \(a+b\), using only the parity recurrences

\[
B(2m)=B(m)+B(m-1)+m,
\qquad
B(2m+1)=2B(m)+m+1.
\]

To apply the inequality, put \(a=k-1\) and \(b=i-k\). Then \(a+b+1=i\) and \(\min(a,b)=k-1\), so

\[
B(i)-B(k-1)-B(i-k)\ge k.
\]

Thus every candidate in the maximum is at most \(B(i)\). The balanced candidate equals \(B(i)\) by the parity recurrences, which proves both the maximizer conjecture and the closed form.

## Consequence for the permutation discussion

The cited discussion uses the reduction

\[
S_n=x_{n-2}+n-1.
\]

Under that reduction, the theorem gives

\[
\boxed{S_n=B(n-2)+n-1.}
\]

Equivalently, \(S_n\) is the \((n-1)\)-st term of [OEIS A330038](https://oeis.org/A330038). The balanced choice at every stage supplies the optimality step needed by the proposed greedy construction in the source discussion.

The values for \(2\le n\le12\) are

\[
1,3,5,8,10,13,16,20,22,25,28.
\]

The repository also checks these values by directly enumerating all permutations for \(n\le9\), independently of the recurrence.

## Reproduce the checks

Python 3.10+ is sufficient; no third-party packages are needed.

```bash
python3 src/verify.py --max-n 2000
python3 -m unittest discover -s tests -v
```

Or:

```bash
make verify
make test
```

The verifier checks:

1. the full maximum recurrence against \(x_i=B(i)\);
2. that the balanced index is always a maximizer;
3. the key inequality and all parity identities;
4. \(S_n=B(n-2)+n-1\) against exhaustive permutation enumeration for \(n\le9\).

Finite computation is only a cross-check. The proof in `docs/proof.md` covers all indices.

## Repository layout

```text
.
├── .github/workflows/tests.yml
├── docs/proof.md
├── docs/source-and-status.md
├── paper/main.tex
├── paper/main.pdf
├── src/verify.py
├── tests/test_verify.py
├── README.zh-CN.md
├── Makefile
└── LICENSE
```

## Publish on GitHub

```bash
git init
git add .
git commit -m "Prove the balanced-maximizer conjecture"
git branch -M main
git remote add origin https://github.com/YOUR-USER/popcount-balanced-maximizer.git
git push -u origin main
```

Suggested topics: `combinatorics`, `binary-numbers`, `popcount`, `recurrence-relations`, `optimization`, `mathematics`.

## Source and priority status

The source is a public MathOverflow discussion, not a peer-reviewed named conjecture. On **2026-12-19**, the question page displayed no answers, and the final comment explicitly identified the balanced-maximizer statement as the remaining unproved step. Exact-title and formula searches did not locate a duplicate proof. This is a limited collision check, not a guarantee of priority; recheck the source thread before submission. See [the detailed status note](docs/source-and-status.md).

## License

MIT; see [LICENSE](LICENSE).
