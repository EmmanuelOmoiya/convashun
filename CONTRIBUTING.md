# Contributing to convashun 🟢

Thank you for checking out `convashun`! We welcome contributions from developers, technical writers, and the engineering community-including our peers at Aurora Robotics.

Follow these guardrails to ensure your pull requests are reviewed and merged quickly.

## Code Style Guide
To keep our codebase clean and standardized across different operating systems, we enforce formatting using `ruff`:
* Run `uv run ruff format .` to auto-format your Python code before committing.
* Run `uv run ruff check .` to check for syntax improvements and linting alerts.

## Strategic Workflow to Build Changes
1. **Fork** the repository and create your development branch from `develop`.
2. Add your features or bug fixes.
3. **Write Tests:** Every command tweak or dependency addition must include an accompanying test inside the `tests/` directory.
4. **Run Verification Locally:** Ensure everything functions perfectly by executing:
   ```bash
   uv run pytest
   ```
5. Commit your work using clean messages following **Conventional Commits**:
   * `feat: add markdown-to-pdf pipeline support`
   * `fix: prevent color depth degradation on cmyk paths`

## Submitting Pull Requests
* Open a PR targeting our `develop` branch.
* Ensure all your pipeline test matrix grids turn **green** inside GitHub Actions.
* A maintainer will review your logic within a few days. Thank you for making our file utility robust!
