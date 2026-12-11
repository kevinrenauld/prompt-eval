# Prompt Evaluation Tool
A Python CLI for regression testing structured language-model outputs. It checks JSON validity and expected field values against saved responses.

## Run
Requires Python 3. No external packages.

```sh
python evaluate.py cases.json
python -m unittest -v
```
The included synthetic fixture deliberately contains one pass and two failures. Replace responses with actual model outputs to evaluate a model. This version does not call an API or measure semantic quality.

## Next steps
Add a model adapter, compare prompt variants, and export evaluation metrics. Never commit API keys.
