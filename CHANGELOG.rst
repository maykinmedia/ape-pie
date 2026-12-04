=========
Changelog
=========

0.3.0 (2026-12-04)
==================

Feature release.

**New features**

* Added an ``@endpoint`` decorator for client functions, supporting path template
  interpolation from function arguments and parsing resolved URLs back into their path
  parameters.
* Confirmed support for modern Python versions.

**Bugfixes**

* [#3] Fixed naively assigning the attributes passed through ``request_kwargs``, now the
  target data type is taken into account.
* Prevented session cleanup happening when nested client context managers exit until
  the outermost context is exited.
* Fixed a bug where mutation to class attributes would affect other clients.

**Project maintenance**

* Added missing Codecov token for CI coverage reporting.
* Dropped the types-requests stub package, new requests versions ship their own types.
* Bumped github actions versions.
* Removed the ``Any`` usage in our types.
* Configured bump-my-version for prereleases.
* Dropped support for the end of life python version 3.10.
* Added zizmor and harden the Github actions workflows.
* Switched dev tooling:

  - tbump -> bump-my-version
  - black/isort/flake8 -> Ruff

0.2.0 (2024-06-18)
==================

Add Python 3.9 support.

0.1.0 (2023-10-06)
==================

Extacted the code from Open Forms and published it on PyPI under "ape-pie".
