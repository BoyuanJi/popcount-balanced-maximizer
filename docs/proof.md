# Complete proof

**Author:** Boyuan Ji (计博远), undergraduate student at China Agricultural University.

## 1. Statement

Consider the recurrence

\[
x_0=0,\qquad x_1=1,
\]
\[
x_i=\max_{1\le k\le\lfloor(i+1)/2\rfloor}
\{k+x_{k-1}+x_{i-k}\}\qquad(i\ge2). \tag{1}
\]

We prove that the balanced index

\[
k_i=\left\lfloor\frac{i+1}{2}\right\rfloor
=\left\lceil\frac{i}{2}\right\rceil
\]

is always a maximizer and obtain an explicit formula for every \(x_i\).

Let \(s_2(r)\) be the number of ones in the binary expansion of \(r\), with \(s_2(0)=0\). Define

\[
B(n)=\sum_{r=0}^{n}s_2(r)\quad(n\ge0),\qquad B(-1)=0. \tag{2}
\]

The main result is

\[
\boxed{x_i=B(i)\quad(i\ge0).} \tag{3}
\]

## 2. Parity recurrences for the popcount sum

**Lemma 1.** For every \(m\ge0\),

\[
B(2m)=B(m)+B(m-1)+m, \tag{4}
\]
\[
B(2m+1)=2B(m)+m+1. \tag{5}
\]

**Proof.** The identities

\[
s_2(2q)=s_2(q),\qquad s_2(2q+1)=s_2(q)+1
\]

follow by appending a binary digit. Pairing \(2q\) with \(2q+1\) gives

\[
B(2m+1)=\sum_{q=0}^{m}(2s_2(q)+1)=2B(m)+m+1.
\]

Removing the final term \(s_2(2m+1)=s_2(m)+1\) yields

\[
B(2m)=2B(m)+m-s_2(m)-1+1
= B(m)+B(m-1)+m,
\]

where \(B(m)=B(m-1)+s_2(m)\) was used. \(\square\)

## 3. The binary defect and its parity identities

For \(a,b\ge0\), define the symmetric **binary defect**

\[
D(a,b)=B(a+b+1)-B(a)-B(b). \tag{6}
\]

For use in the parity formulas, also set

\[
D(-1,t)=D(t,-1)=0\qquad(t\ge0). \tag{7}
\]

**Lemma 2.** For all \(u,v\ge0\),

\[
D(2u,2v)=D(u-1,v)+D(u,v-1)+1, \tag{8}
\]
\[
D(2u,2v+1)=D(u,v)+D(u-1,v), \tag{9}
\]
\[
D(2u+1,2v+1)=2D(u,v). \tag{10}
\]

**Proof.** Substitute Lemma 1 into (6). For two even arguments,

\[
\begin{aligned}
D(2u,2v)
&=B(2(u+v)+1)-B(2u)-B(2v)\\
&=2B(u+v)+u+v+1\\
&\quad -(B(u)+B(u-1)+u)
 -(B(v)+B(v-1)+v)\\
&=(B(u+v)-B(u-1)-B(v))\\
&\quad +(B(u+v)-B(u)-B(v-1))+1\\
&=D(u-1,v)+D(u,v-1)+1.
\end{aligned}
\]

For an even and an odd argument,

\[
\begin{aligned}
D(2u,2v+1)
&=B(2(u+v+1))-B(2u)-B(2v+1)\\
&=B(u+v+1)+B(u+v)+u+v+1\\
&\quad -(B(u)+B(u-1)+u)-(2B(v)+v+1)\\
&=D(u,v)+D(u-1,v).
\end{aligned}
\]

Finally,

\[
\begin{aligned}
D(2u+1,2v+1)
&=B(2(u+v+1)+1)-B(2u+1)-B(2v+1)\\
&=2B(u+v+1)+u+v+2\\
&\quad -(2B(u)+u+1)-(2B(v)+v+1)\\
&=2D(u,v).
\end{aligned}
\]

All formulas remain valid when \(u=0\) or \(v=0\), by (7). \(\square\)

By symmetry, the mixed parity formula with the odd argument first is

\[
D(2u+1,2v)=D(v,u)+D(v-1,u). \tag{11}
\]

## 4. The key inequality

**Theorem 1.** For all integers \(a,b\ge0\),

\[
\boxed{D(a,b)\ge\min(a,b)+1.} \tag{12}
\]

**Proof.** Since \(D\) is symmetric, assume \(a\le b\). Use strong induction on \(a+b\).

If \(a=0\), then

\[
D(0,b)=B(b+1)-B(b)=s_2(b+1)\ge1,
\]

which is the required bound. Now suppose \(a\ge1\), and assume that (12) holds for every pair whose sum is smaller than \(a+b\). There are four parity cases.

### Case 1: \(a=2u,\ b=2v\)

Here \(1\le u\le v\). By (8) and the induction hypothesis,

\[
\begin{aligned}
D(2u,2v)
&=D(u-1,v)+D(u,v-1)+1\\
&\ge u+u+1=2u+1.
\end{aligned}
\]

Indeed, \(D(u-1,v)\ge u\), while \(D(u,v-1)\ge u\) (and is at least \(u+1\) unless \(u=v\)). This is exactly \(\min(a,b)+1\).

### Case 2: \(a=2u,\ b=2v+1\)

Here \(1\le u\le v\). By (9),

\[
\begin{aligned}
D(2u,2v+1)
&=D(u,v)+D(u-1,v)\\
&\ge(u+1)+u=2u+1.
\end{aligned}
\]

### Case 3: \(a=2u+1,\ b=2v\)

The assumption \(a\le b\) implies \(u<v\), so both pairs on the right of (11) are nonnegative. Hence

\[
\begin{aligned}
D(2u+1,2v)
&=D(v,u)+D(v-1,u)\\
&\ge(u+1)+(u+1)=2u+2.
\end{aligned}
\]

### Case 4: \(a=2u+1,\ b=2v+1\)

Here \(0\le u\le v\). If \(u=0\), use the base case \(D(0,v)\ge1\); otherwise use induction. In either situation, (10) gives

\[
D(2u+1,2v+1)=2D(u,v)\ge2(u+1)=2u+2.
\]

All four bounds equal \(a+1=\min(a,b)+1\). Every pair on the right has a strictly smaller coordinate sum than \(a+b\), so the strong induction is valid. \(\square\)

The lower bound is not intended to be sharp for every pair. For example, \(D(0,b)=s_2(b+1)\), which can be arbitrarily large.

## 5. Solution of the recurrence

**Theorem 2.** The recurrence (1) satisfies \(x_i=B(i)\) for every \(i\ge0\). For \(i\ge2\), the balanced index \(k_i=\lceil i/2\rceil\) is always a maximizer.

**Proof.** The initial values agree: \(x_0=B(0)=0\) and \(x_1=B(1)=1\). Fix \(i\ge2\), and inductively assume \(x_j=B(j)\) for all \(j<i\).

For any candidate index \(1\le k\le\lfloor(i+1)/2\rfloor\), put

\[
a=k-1,\qquad b=i-k.
\]

Then \(a+b+1=i\), and \(a\le b\), so \(\min(a,b)=k-1\). The induction hypothesis and Theorem 1 give

\[
\begin{aligned}
k+x_{k-1}+x_{i-k}
&=k+B(k-1)+B(i-k)\\
&\le B(i).
\end{aligned} \tag{13}
\]

It remains to show that the balanced candidate attains \(B(i)\).

If \(i=2m\), then \(k_i=m\), and (4) gives

\[
m+B(m-1)+B(m)=B(2m)=B(i).
\]

If \(i=2m+1\), then \(k_i=m+1\), and (5) gives

\[
m+1+B(m)+B(m)=B(2m+1)=B(i).
\]

Thus the balanced candidate is a maximizer and the maximum equals \(B(i)\), completing the induction. \(\square\)

Other indices may tie with the balanced one. For example, at \(i=4\), both \(k=1\) and the balanced index \(k=2\) give \(5\). The theorem asserts that the balanced index is always optimal, not that it is always unique.

## 6. Conditional consequence for the source permutation problem

The source discussion introduces the reduction

\[
S_n=x_{n-2}+n-1. \tag{14}
\]

Taking that reduction as stated there, Theorem 2 immediately implies

\[
\boxed{S_n=B(n-2)+n-1\qquad(n\ge2).} \tag{15}
\]

Equivalently, \(S_n\) is the \((n-1)\)-st term of OEIS [A330038](https://oeis.org/A330038). The first values, for \(2\le n\le12\), are

\[
1,3,5,8,10,13,16,20,22,25,28.
\]

The reduction (14) from the original permutation problem is quoted from the source discussion; this document does not present a new independent derivation of that reduction. The computational verifier separately enumerates every permutation for \(n\le9\) and confirms (15) in that finite range.
