# Invoice Triage

Rank unusual supplier invoices using vendor history and an Isolation Forest.

Fit on a historical batch and score a separate review queue. Log amount relative to the supplier median, weekend posting and new bank details drive the model. The output includes raw context for investigation. A positive anomaly score indicates an outlier under the fitted threshold. Unseen suppliers use the global median. This score is not a fraud probability.

## Run locally

Use Python 3.12 in a virtual environment. The default run uses the included synthetic fixture.

```sh
python -m pip install -r requirements.txt
python main.py
python -m unittest -v
```

Copy [sample.json](sample.json) to `private-input.json`, edit the values and run `python main.py private-input.json`. Keep sensitive records out of version control.

## Example result

~~~json
[
  {
    "index": 2,
    "vendor": "A",
    "unseen": false,
    "median_multiple": 25.77,
    "weekend": true,
    "new_bank": true,
    "score": 0.0910782688562004
  },
  {
    "index": 1,
    "vendor": "B",
    "unseen": false,
    "median_multiple": 0.91,
    "weekend": false,
    "new_bank": false,
    "score": -0.26397439381503757
  },
  {
    "index": 0,
    "vendor": "A",
    "unseen": false,
    "median_multiple": 1.03,
    "weekend": false,
    "new_bank": false,
    "score": -0.2833782348401385
  }
]
~~~

