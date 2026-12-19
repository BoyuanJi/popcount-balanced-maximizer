# 平衡最大化猜想：完整初等证明

**作者：**计博远，中国农业大学本科生。

本项目给出 [MathOverflow 问题 491202](https://mathoverflow.net/questions/491202/optimal-permutation-for-maximizing-sum-of-minimum-absolute-differences) 讨论中**剩余递推猜想**的完整证明，并附无依赖验算代码。

> 结论：最大值一定能在平衡位置 \(k=\lceil i/2\rceil\) 取得，而且递推有显式解 \(x_i=B(i)\)，其中 \(B(i)\) 是二进制数字 \(0,1,\ldots,i\) 中 1 的总个数。
>
> 边界：本项目证明的是原帖讨论中明确提出的递推猜想；从原排列问题到该递推的约化沿用原帖，不在本文中重新推导。

[English README](README.md) · [完整证明](docs/proof.md) · [来源与状态](docs/source-and-status.md) · [LaTeX 短论文](paper/main.tex) · [PDF 论文](paper/main.pdf)

## 1. 猜想

令 \(x_0=0,x_1=1\)。对 \(i\ge2\)，定义

\[
x_i=\max_{1\le k\le\lfloor(i+1)/2\rfloor}
\{k+x_{k-1}+x_{i-k}\}.
\]

原帖最后一条评论提出的未证明结论是：最大值总能取在

\[
k=\left\lfloor\frac{i+1}{2}\right\rfloor
=\left\lceil\frac{i}{2}\right\rceil.
\]

## 2. 定理

该结论成立，并且

\[
\boxed{x_i=B(i),\qquad B(i)=\sum_{r=0}^{i}s_2(r),}
\]

其中 \(s_2(r)\) 是 \(r\) 的二进制表示中 1 的个数。

例如：

| \(i\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| \(x_i=B(i)\) | 0 | 1 | 2 | 4 | 5 | 7 | 9 | 12 | 13 | 15 | 17 |

## 3. 证明核心

令

\[
D(a,b)=B(a+b+1)-B(a)-B(b).
\]

关键的二进制不等式是

\[
\boxed{D(a,b)\ge\min(a,b)+1\qquad(a,b\ge0).}
\]

只用下面两个奇偶递推，对 \(a+b\) 作强归纳即可证明：

\[
B(2m)=B(m)+B(m-1)+m,
\qquad
B(2m+1)=2B(m)+m+1.
\]

取 \(a=k-1,b=i-k\)，便有 \(a+b+1=i\)，且 \(\min(a,b)=k-1\)，所以

\[
B(i)-B(k-1)-B(i-k)\ge k.
\]

这意味着所有候选项都不超过 \(B(i)\)。而平衡位置的候选项恰好等于 \(B(i)\)，故平衡位置必为最大值位置，同时得到 \(x_i=B(i)\)。完整奇偶分类见 [`docs/proof.md`](docs/proof.md)。

## 4. 对原排列问题的推论

原帖讨论使用约化

\[
S_n=x_{n-2}+n-1.
\]

在该约化下，本文定理立即给出

\[
\boxed{S_n=B(n-2)+n-1.}
\]

即 \(S_n\) 等于 [OEIS A330038](https://oeis.org/A330038) 的第 \(n-1\) 项。平衡选择也补上了原帖贪心构造最优性论证中所缺的递推步骤。

当 \(2\le n\le12\) 时，数值为

\[
1,3,5,8,10,13,16,20,22,25,28.
\]

代码还在 \(n\le9\) 时直接枚举全部排列，独立核对这些数值。

## 5. 运行验证

只需 Python 3.10 或更高版本，无第三方依赖：

```bash
python3 src/verify.py --max-n 2000
python3 -m unittest discover -s tests -v
```

验证内容包括：完整最大化递推、平衡最大值位置、关键不等式、全部奇偶恒等式，以及 \(n\le9\) 的全排列穷举。

有限验算只是查错手段，通用结论由文档中的数学证明保证。

## 6. 发布定位

建议标题：

> Proof of the Balanced-Maximizer Conjecture in MathOverflow 491202

不建议写成“解决著名排列猜想”。准确说法是：**解决了一个公开 MathOverflow 讨论中明确留下的递推猜想**。

截至 2026 年 12 月 19 日，原问题页面未显示回答，最后一条评论把平衡最大化结论列为尚未证明的步骤。精确标题和公式检索未找到同题证明，但检索不构成优先权保证；正式投稿前应再次检查原帖。

## 许可证

MIT，见 [LICENSE](LICENSE)。
