# Repository instructions

## Environment and dependencies

- Pixi owns the Python interpreter, development tools, environments, supported platforms, tasks, and `pixi.lock`.
- Run repository commands through `pixi run`. Do not use bare `pip install` or invoke environment tools from an unmanaged shell.
- Add conda-forge environment and development packages with `pixi add PACKAGE`. Put distributed application runtime dependencies in the `dependencies` array under `[project]` in `pyproject.toml` (the `project.dependencies` field), then run `pixi lock`, so wheel metadata includes `Requires-Dist`. Use `pixi add --pypi PACKAGE` only for PyPI tools owned exclusively by the Pixi development environment.
- Keep `linux-64`, `win-64`, and `osx-arm64` solvable in the lock file. Do not hand-edit `pixi.lock`.
- `pyproject.toml` owns Python distribution metadata, build configuration, the console entry point, source package mapping, and pytest configuration. Do not duplicate that metadata in `pixi.toml`.

## Checks and generated files

- Run `pixi run check` as the full quality gate before reporting completion. It checks formatting, lint, types, tests, and package builds.
- Use `pixi run format` and `pixi run lint-fix` only when their source edits are expected. Review those edits before continuing.
- When a dependency or Pixi configuration changes, run `pixi lock`, inspect the manifest and lock diffs, then run `pixi lock --check` and `pixi run check`.
- `dist/` contains ignored build output. Do not commit it.

## Repository Skills

- Read [`.agents/skills/use-pixi/SKILL.md`](.agents/skills/use-pixi/SKILL.md) (`$use-pixi`) before explaining or changing Pixi manifests, dependencies, platforms, targets, features, environments, tasks, lock files, CI commands, or IDE setup.
- Read [`.agents/skills/install-torch/SKILL.md`](.agents/skills/install-torch/SKILL.md) (`$install-torch`) when the target backend and platform are already explicit and Torch must be installed.
- Read [`.agents/skills/setup-torch/SKILL.md`](.agents/skills/setup-torch/SKILL.md) (`$setup-torch`) when the host environment must be detected, an accelerator candidate must be selected, or installed Torch must be verified on a real device.
- Read [`.agents/skills/use-docker-buildx-for-building/SKILL.md`](.agents/skills/use-docker-buildx-for-building/SKILL.md) (`$use-docker-buildx-for-building`) before building or validating a Docker image with Buildx; derive the Dockerfile, context, image identity, platform, and smoke check from repository evidence.

Torch is optional and must not be added to the default template unless a task explicitly requests it. When adding it, install a mutually compatible `torch`, `torchvision`, and `torchaudio` trio from one official release group; never omit a member or mix release rows. Do not infer that a local CUDA toolkit is installed from the CUDA field printed by `nvidia-smi`.
