# Pixi-first Python application template

A cross-platform Python 3.13 application template with its development environment in `pixi.toml` and package metadata in a separate `pyproject.toml`.

- Pixi owns the interpreter, development tools, supported platforms, tasks, and lock file.
- `pyproject.toml` and Hatchling own the installable Python distribution.
- Ruff, ty, and pytest provide formatting, linting, type checking, and tests.
- GitHub Actions runs the same check task on Linux, Windows, and macOS.
- Repository-local agent Skills document Pixi usage, Docker Buildx workflows, and optional PyTorch setup.

## Quick start

Install [Pixi](https://pixi.sh/latest/installation/), then run from the repository root:

```shell
pixi install
pixi run check
pixi run python-app Pixi
```

The final command should print `Hello, Pixi!`.

The workspace supports `linux-64`, `win-64`, and `osx-arm64`. Keep `pixi.lock` committed to version control so the resolved dependencies for all three platforms remain reproducible.

## Commands

| Command | Purpose |
| --- | --- |
| `pixi run format` | Format Python files with Ruff. |
| `pixi run format-check` | Check Ruff formatting without changing files. |
| `pixi run lint` | Run Ruff lint checks. |
| `pixi run lint-fix` | Apply Ruff's safe automatic lint fixes. |
| `pixi run typecheck` | Type-check `src/` and `tests/` with ty. |
| `pixi run test` | Run the pytest suite. |
| `pixi run build` | Build the wheel and source distribution with Hatchling. |
| `pixi run check` | Run format, lint, type, test, and build checks. |

Use the fixing commands only when you intend to modify source files. Run `pixi run check` before opening a pull request.

## Configuration ownership

Configuration is split by responsibility:

- `pixi.toml` owns Python 3.13, development tools, supported platforms, the editable local package, task definitions, and the inputs used to produce `pixi.lock`.
- `pixi.lock` records exact conda and PyPI resolutions for every declared platform. Do not edit it by hand.
- `pyproject.toml` owns distribution metadata, the Hatchling build, the `python-app` console entry point, the `src/python_app` package mapping, and pytest configuration.
- `ruff.toml` owns formatting and lint rules.
- `ty.toml` owns static type-checking scope and interpreter settings.
- `.github/workflows/ci.yml` runs the locked Pixi environment on the three CI operating systems.
- `.vscode/` contains recommended extensions and editor settings; see [the VS Code setup guide](.vscode/README.md).

This repository does not use `.prototools`. Pixi is the environment and development-tool manager.

Add conda-forge environment and development packages with `pixi add PACKAGE`. Add an application runtime dependency to the `dependencies` array under `[project]` in `pyproject.toml` (the `project.dependencies` field), then run `pixi lock`; this keeps the dependency in the built wheel's `Requires-Dist` metadata as well as the Pixi environment. Use `pixi add --pypi PACKAGE` only for a PyPI tool that belongs exclusively to the Pixi development environment and must not become a runtime requirement of the distributed application. Do not use bare `pip install`: it bypasses the manifest and lock file. Even after selecting `.pixi/envs/default` as the VS Code interpreter for language services and debugging, run project commands through `pixi run`.

## Repository Skills and optional PyTorch support

PyTorch is intentionally absent from the default manifest and lock file. The repository includes four agent Skills under `.agents/skills/`:

- `$use-pixi` explains Pixi manifests, targets, features, environments, tasks, lock files, CI, and editor boundaries.
- `$install-torch` installs an explicitly selected backend using a compatible `torch`, `torchvision`, and `torchaudio` release trio.
- `$setup-torch` inspects the host, proposes CPU, MPS, or a concrete CUDA wheel channel, delegates installation to `$install-torch`, and verifies the actual runtime device with computation.
- [`$use-docker-buildx-for-building`](.agents/skills/use-docker-buildx-for-building/SKILL.md) inspects repository evidence to derive an explicit-platform Buildx build, loaded image name, and bounded runtime smoke check without guessing Dockerfile context or image identity.

Always keep `torch`, `torchvision`, and `torchaudio` aligned to one release group published by PyTorch. The CUDA value printed by `nvidia-smi` describes the maximum CUDA level supported by the driver; it does not report an installed CUDA toolkit and does not prove that `nvcc` is available.

## Layout

```text
.
├── .agents/skills/       # Pixi, Docker Buildx, and optional PyTorch guidance
├── .github/workflows/    # Three-OS GitHub Actions checks
├── .vscode/              # Recommended extensions and editor setup
├── src/python_app/       # Application package and console entry point
├── tests/                # Application and Skill helper tests
├── pixi.toml             # Environment, dependencies, platforms, and tasks
├── pixi.lock             # Cross-platform resolved dependencies
├── pyproject.toml        # Python distribution and build configuration
├── ruff.toml             # Formatter and linter configuration
└── ty.toml               # Type-checker configuration
```

Build artifacts are written to the ignored `dist/` directory.

## Rename after creating from the template

This template intentionally has no initializer script. After creating a repository from it, rename the example project manually so every public name remains an explicit choice:

1. Replace the template name and description in this `README.md`.
2. Change `workspace.name` and the workspace description in `pixi.toml`, and review and update its `workspace.authors` value as appropriate.
3. Change `project.name` and the console command in `pyproject.toml`, and review and update its `project.authors` value as appropriate. Add new package authors through `workspace.authors` and `project.authors` when needed. Keep the existing MIT copyright and permission notice in `LICENSE`; do not remove or replace them. If needed, add a new copyright line alongside the existing one.
4. Change the editable `python-app` key under `pixi.toml`'s `[pypi-dependencies]` to the new distribution name so it matches `project.name`.
5. Rename `src/python_app`, its Python imports, and the Hatchling package path.
6. Rename or update the example tests and command assertions.
7. Use your editor's workspace search for `template-python-pixi`, `python-app`, and `python_app`, or run this single-line command in a POSIX shell or PowerShell with Git installed:

   ```shell
   git grep -n -E 'template-python-pixi|python-app|python_app' -- README.md AGENTS.md pixi.toml pyproject.toml src tests .github .vscode .agents
   ```

   Update project-owned names and any test fixtures that should follow the rename. A deliberate generic example may remain, so review the matches and update the expected residuals instead of requiring this search to return no results.
8. Regenerate and verify the environment:

   ```shell
   pixi lock
   pixi lock --check
   pixi run check
   ```
