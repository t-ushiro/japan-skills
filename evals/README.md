# Checks

`sample-good.md` passes and `sample-bad.md` fails the mechanical check. They show the format only; their content is placeholder text.

```bash
python3 plugins/japan-market-research/scripts/check_report.py evals/sample-good.md   # 0 problems
python3 plugins/japan-market-research/scripts/check_report.py evals/sample-bad.md    # lists the problems
python3 evals/test_check.py                                                          # runs both
```

The mechanical check only proves that the evidence is present and well-formed. Whether the answers are *right* needs questions with known answers, checked by someone who reads Japanese. That answer key is what the Pro edition is for (see the main README).
