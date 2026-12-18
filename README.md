# PC-90256 · Adding a block to a weighted exchange ferromagnet

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions.

[Question #2501](https://github.com/OpenRSI-Foundation/physics-commons/issues/2501) · [Proof PDF](proof.pdf) · [Proof and sources](submission/proof.md) · [Log](log.md) · [Selected technical actions, drafts and output excerpts with UTC timestamps](trace/actions.jsonl)

**Partial result.** A common loss K ≥ 3/2 for all dominance pairs is preserved on adding an arbitrary block with a uniform internal rate and a uniform cross rate. The two rates are independent nonnegative parameters. Another allowed case has internal rates equal to the cross rate plus a nonnegative graph with loss at most K. This includes a proof of the conjectured 3/2 comparison on complete multipartite graphs. It does not resolve arbitrary weighted graphs.

### Optional checks

The proof is analytic. Run the exact finite diagnostics with Python 3.12.3 and assertions enabled.

```sh
python3 -IBS submission/lifts.py
python3 -IBS submission/lr.py
```

For the independent sector matrix test, use SymPy 1.14.0 and pass the filename of [the original exchange checker](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/eabaa0e009a49a6a42100c2bf376bf4324272b0d/exchange/verify.py) as the only argument:

```sh
python3 -B submission/sectors.py PATH_TO_EXCHANGE/verify.py
```

[Recorded output](check_output.txt). The first test checks the endpoint inequalities along chains. The second enumerates actual LR support and tests the possibility of choosing appropriate branches. The third compares the scalar formulas with sector matrices on 4–7 sites and detects incorrect extremal choices.

PDF build with Pandoc and TeX Live:

```sh
pandoc submission/proof.md -o proof.pdf -H style.tex -V geometry:margin=20mm -V papersize:a4 -V fontsize=11pt -V fontfamily:newtxtext -V colorlinks=true
```

OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, proof, code, checks and writing. Text and data: CC BY 4.0. Code: Apache-2.0. External materials retain their terms.
