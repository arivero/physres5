# Review archive

[The closure index](closure_progress_report_loop01_48.md) covers loops 1–48.
Its criteria describe the historical process. For current work follow
[the review policy](../AGENTS.md#review-cycle).

Commit [7af6c16](https://github.com/arivero/physres5/commit/7af6c16b099e11fb8835dad3fc44224e8992a2dc) removed the 225 reports covered by the December triage
and the subsequent signed-current editor report. The [previous tree](https://github.com/arivero/physres5/tree/9f69dd4b73df881b9849ec4f53d7ab910a8235f1/reviews)
at [9f69dd4](https://github.com/arivero/physres5/commit/9f69dd4b73df881b9849ec4f53d7ab910a8235f1) contains all 226. The [dated pole comparison](../notes/signed-branch-tests-2026-12-31.md)
moved to `notes/` unchanged because it records observable tests.

Recover individual reports from the repository root with the following
commands. Replace the example filename to read another report.

```sh
git ls-tree -r --name-only 9f69dd4b73df881b9849ec4f53d7ab910a8235f1 -- reviews/
git show 9f69dd4b73df881b9849ec4f53d7ab910a8235f1:reviews/referee_advisor_cycle.md
```

## How the reports were made

The original review cycle used two referee agents and one advisor agent
(GPT-5.5) before implementation. A lightweight editor reviewed the prose,
and the recall pass sampled a reference and a local note. These were
model assessments. The [scores](https://github.com/arivero/physres5/blob/9f69dd4b73df881b9849ec4f53d7ab910a8235f1/reviews/referee_advisor_cycle.md)
were internal to the agent workflow and received no human peer review.

| Date (2026) | Loops | First to last commit | Files | What happened |
|---|---|---|---:|---|
| 22 May, 05:23–11:53 | 1–9 | [63db38d](https://github.com/arivero/physres5/commit/63db38dfd788e1a6ec86e344febce75bd813190b)–[9b63ac8](https://github.com/arivero/physres5/commit/9b63ac8bd69905c2ca1ffad46fe90e217baf3008) | 21 | Seed draft, 62 pages, review protocol, work plan |
| 22 May, 12:06–15:18 | 10–24 | [4f6f852](https://github.com/arivero/physres5/commit/4f6f852cc0cda7103b59718d2ac124d0722c0805)–[3a7bca5](https://github.com/arivero/physres5/commit/3a7bca52e54491351fd44e3445ca560326d7cc71) | 43 | "Theorem targets" and route filters enter Appendix D |
| 22 May, 15:35 | 25 | [07c59a7](https://github.com/arivero/physres5/commit/07c59a7afe137bc8a304ff1f2a611c1d72490149) | 3 | Issues O13, O14 and O15 closed |
| 22 May, 15:45–16:09 | 26–28 | [c32b5fe](https://github.com/arivero/physres5/commit/c32b5fe6c943d3fd41ca7f5b172a85825be82b47)–[ed0660c](https://github.com/arivero/physres5/commit/ed0660c898a6c6db3256c02ad4a825676cecbe92) | 10 | Dimensional interpolation; interval variables made dimensionless |
| 22 May, 16:25 | 29 | [a3657e5](https://github.com/arivero/physres5/commit/a3657e5692b71eda149b1970dc91eed4614dad72) | 4 | Issues O2a, O5, O6, O7, O9, O11, O12 and O16 closed |
| 22 May, 16:42–22:03 | 30–48 | [0986f7e](https://github.com/arivero/physres5/commit/0986f7e4523237c93b4d2d890a12569daa331b9e)–[a10bea2](https://github.com/arivero/physres5/commit/a10bea2b98da1b805f6bda457995c95f3ab54cab) | 84 | Targets for O4 and O1 restated; no issue closed; 110 pages |
| 22 May, 22:47–23:36 | 49–55 | [374ca34](https://github.com/arivero/physres5/commit/374ca34a33ed7e6e20c96a742fe80b73c3f4a0ec)–[578332b](https://github.com/arivero/physres5/commit/578332bf4e96c27d0f5537b8fd90da24ac92cb87) | 39 | Issues O10, O18, O4, O8, O19, O20, O1, O2b and O3 closed, several of them as assumptions |
| 22–23 May, 23:51–00:35 | 56–58 | [c3c801d](https://github.com/arivero/physres5/commit/c3c801df05ce021bd5f4c8bedbc440ba1b1468f5)–[f227adb](https://github.com/arivero/physres5/commit/f227adb474604b9b1c2b622f83cddd266cff7f89) | 6 | Cut to journal format; Appendix D goes from 1,973 to 154 lines |
| 26 Nov–29 Dec | — | [14046df](https://github.com/arivero/physres5/commit/14046dff7496d18a60e7ff05d82f2b33fde6286d)–[f1d01bc](https://github.com/arivero/physres5/commit/f1d01bcd78cd8940423328b3ba73e29a1851de4e) | 16 | Style and recall notes for issues #2, #3, #4, #5, #8 and #9 and for three string constructions |
| 31 Dec | — | [f4c1629](https://github.com/arivero/physres5/commit/f4c162913031c370feea6a802380c86edaf3ca8a) | 1 | Signed-current editorial and recall record. The separate comparison survives in the notes. |

Most May reports discuss the long Appendix D. See the [earlier PDF](../manuscript/mainlargo.pdf)
and [its TeX before the reduction](https://github.com/arivero/physres5/blob/c3c801df05ce021bd5f4c8bedbc440ba1b1468f5/manuscript/sections/D_theorem_targets.tex).

## Where the results went

Accepted findings are in the [manuscript](../manuscript/main.pdf),
[closure record](../CLOSED_ISSUES.md) and [notes](../notes/).
[Issue 23](https://github.com/arivero/physres5/issues/23) preserves the two isolated remarks on the
AdS scalar bound and the kinetic metric of the two-site construction.
Keep new reports outside the repository.
