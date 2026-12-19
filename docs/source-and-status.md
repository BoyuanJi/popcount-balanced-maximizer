# Source, scope, and priority status

## Source problem

- **MathOverflow question:** [Optimal permutation for maximizing sum of minimum absolute differences](https://mathoverflow.net/questions/491202/optimal-permutation-for-maximizing-sum-of-minimum-absolute-differences)
- **Question ID:** 491202
- **Original topic:** maximizing \(\sum_i d_i\) over permutations, where \(d_i\) is the distance from \(a_i\) to the nearest later entry.
- **Related sequence:** [OEIS A330038](https://oeis.org/A330038).

The question's final comment defines \(x_{n-2}=S_n-(n-1)\), states the recurrence

\[
x_i=\max_{1\le k\le\lfloor(i+1)/2\rfloor}
\{k+x_{k-1}+x_{i-k}\},
\]

and explicitly says that the author did not know how to prove that the maximum is always attained at \(k=\lfloor(i+1)/2\rfloor\). That is the precise conjecture proved in this repository.

## Status check

Checked on **2026-12-19**:

- the MathOverflow page displayed no answers;
- its final visible comment still identified the balanced-maximizer statement as unproved;
- limited exact-title, formula, sequence, and repository-name searches did not locate a duplicate proof or an existing repository with this project's name.

These observations are a collision check, **not a guarantee of mathematical priority**. Search indexes and web pages can be incomplete or change after the check. Before a paper submission or a public priority claim, recheck the source thread, OEIS, arXiv, relevant journals, and code repositories.

## What is proved here

1. The balanced index is always a maximizer of the recurrence.
2. The full recurrence has the closed form
   \[
   x_i=B(i)=\sum_{r=0}^{i}s_2(r).
   \]
3. The auxiliary inequality
   \[
   B(a+b+1)-B(a)-B(b)\ge\min(a,b)+1
   \]
   holds for all \(a,b\ge0\).
4. Under the source discussion's reduction \(S_n=x_{n-2}+n-1\), one obtains
   \[
   S_n=B(n-2)+n-1.
   \]

## Scope limitation

This is a public MathOverflow discussion, not a peer-reviewed named conjecture with an established priority record. The reduction from the original permutation optimization problem to the recurrence is taken from that discussion and is **not independently re-derived in the proof**. Accordingly, accurate wording is:

> A proof of the balanced-maximizer conjecture left open in MathOverflow question 491202, with the closed form \(x_i=B(i)\).

Avoid the broader claim that this repository independently settles every step of the original permutation problem. The exhaustive permutation checks through \(n=9\) are consistency tests, not a substitute for the general reduction.

## Suggested citation of the source discussion

> Wu Guiping, “Optimal permutation for maximizing sum of minimum absolute differences,” MathOverflow question 491202, April 2025. https://mathoverflow.net/questions/491202/

The comments by Rob Pratt and Daniel Weber are part of the cited discussion and should be retained when describing the origin of the recurrence and the connection with A330038.
