# Installation and runtime prerequisites

## Offline pattern

The bundled username-hit fixture is normalized using Python's standard library. No Sherlock binary, platform account, network access, or username is required:

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional Sherlock 0.16.2

The README records Sherlock 0.16.2 as a historical fleet version. The cookbook does not install or run the upstream tool. Follow the exact-version installation instructions in the official [Sherlock project](https://github.com/sherlock-project/sherlock); verify the release/tag and Python dependency requirements before installing in a dedicated virtual environment. Do not use a global Python environment or infer that the offline fixture verifies live platform coverage.

Live username checks can expose or process personal data and may trigger platform rate limits. Run only against a username you own or are authorized to research, comply with each site's terms, and avoid automated high-volume checks. No live username or platform query is authorized by this cookbook.

**Status: offline fixture runnable; Sherlock 0.16.2 installation and live site checks remain unverified.**
