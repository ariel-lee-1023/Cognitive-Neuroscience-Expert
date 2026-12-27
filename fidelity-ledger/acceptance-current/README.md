# December regression after the population-code revision

The [twelve responses and independent judgments](results.json) passed 24 of 25 criteria. Eleven responses met every listed criterion. The [previous review](../acceptance-development/README.md) had the same total with a different limitation. On the [population task](runs/information-count/answer.md), this run explains how shared noise affects a sum and a difference.

The [retention answer](runs/exponential-axis/answer.md) derived the axes, slopes and intercepts. It addressed fitting noisy counts. The grader gave partial credit on scope because the answer stopped before explaining how two mechanisms could lead to identical retention.

## A counterexample for readers

Suppose 80% of items are encoded. At delay *t*, each encoded trace survives with probability $0.9^t$. A surviving trace always yields recall. Now suppose those encoded traces all persist and access succeeds with probability $0.9^t$. Under independent Bernoulli sampling with one probe per item, both accounts give the same recall probability, $0.8 × 0.9^t$, and the same distribution of counts at every tested delay. More observations at the same delays sharpen that curve without separating storage from access.

An intervention that changes access while leaving storage intact could separate the predictions. That last assumption needs its own evidence. A cue could also supply the answer or allow reconstruction.

This is a new teaching example and [numerical check](../../tests/test_retention_example.py). It leaves the saved answer and grade intact. The [modeling reference](../../references/reference-stocco-explanatory-models.md) already flags the distinction. These repeated prompts are regression evidence only.
