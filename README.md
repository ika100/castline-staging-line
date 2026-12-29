# castline-staging-line

The line repo of the owner's **staging** [Castline](https://ika100.github.io/castline-gitops/): a small, real Python
project in which staging builds test changes before a version goes to prod. Every environment has a line repo of its
own, because two Castlines on one repo claim each other's issues.

```bash
python -m pip install -e '.[test]'
python -m pytest
```

There is no license. This is a test bed, not a library to reuse.
