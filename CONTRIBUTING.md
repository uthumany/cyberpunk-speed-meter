# Contributing to Cyberpunk Terminal Internet Speed Meter

We welcome contributions to the Cyberpunk Terminal Internet Speed Meter project! To ensure a smooth and collaborative development process, please follow these guidelines.

## How to Contribute

1.  **Fork the repository:** Start by forking the project to your GitHub account.
2.  **Clone your fork:** Clone your forked repository to your local machine.
    ```bash
    git clone https://github.com/YOUR_USERNAME/cyberpunk-speed-meter.git
    cd cyberpunk-speed-meter
    ```
3.  **Create a new branch:** Create a new branch for your feature or bug fix.
    ```bash
    git checkout -b feature/your-feature-name
    ```
4.  **Make your changes:** Implement your changes, ensuring they adhere to the project's coding style and conventions.
5.  **Test your changes:** Run existing tests and add new ones if necessary to cover your changes.
    ```bash
    make test
    ```
6.  **Commit your changes:** Write clear and concise commit messages.
    ```bash
    git commit -m "feat: Add new feature X" # or "fix: Resolve bug Y"
    ```
7.  **Push to your fork:** Push your changes to your forked repository.
    ```bash
    git push origin feature/your-feature-name
    ```
8.  **Create a Pull Request:** Open a pull request from your fork to the `main` branch of the original repository. Provide a detailed description of your changes.

## Code Style

-   We use `black` for code formatting. Please run `black .` before committing your changes.
-   We use `ruff` for linting. Please ensure your code passes `ruff` checks.

## Reporting Bugs

If you find a bug, please open an issue on GitHub with the following information:

-   A clear and concise description of the bug.
-   Steps to reproduce the behavior.
-   Expected behavior.
-   Screenshots or error messages, if applicable.
-   Your operating system and Python version.

## Feature Requests

For feature requests, please open an issue on GitHub and describe the feature you'd like to see, why it's useful, and any potential implementation ideas.

Thank you for contributing!
