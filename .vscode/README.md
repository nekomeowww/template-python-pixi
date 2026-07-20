# Visual Studio Code setup

Install the extensions recommended by this workspace when Visual Studio Code prompts you. You can also open **Extensions: Show Recommended Extensions** from the Command Palette.

Create the locked development environment from the repository root:

```shell
pixi install --locked
```

For editor language services and debugging, run **Python: Select Interpreter** and choose the interpreter inside Pixi's default environment:

- POSIX: `.pixi/envs/default/bin/python`
- Windows: `.pixi\envs\default\python.exe`

Do not depend on that manually selected interpreter for project commands. Terminal commands, editor tasks, tests, and CI should run through `pixi run`, for example:

```shell
pixi run --locked check
pixi run --locked test
```

## Configuration ownership

- `pixi.toml` owns the cross-platform development environment, tool dependencies, and task entry points. `pixi.lock` records the exact resolved environment.
- `pyproject.toml` owns Python package metadata, the build backend, source layout, and Python-tool project configuration.
- Ruff owns formatting, import organization, and linting.
- ty owns static type checking.
- pytest owns the test suite and test discovery.

Keeping commands behind Pixi tasks gives local shells, Visual Studio Code workflows, and GitHub Actions the same tool versions and behavior.
