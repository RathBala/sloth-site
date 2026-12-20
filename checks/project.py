"""Check site sources without rewriting the tracked development CSS."""
from pathlib import Path
from tempfile import TemporaryDirectory


def check(level, files, run):
    for script in ("check:repo-hygiene", "check:copy"):
        run("yarn", script)
    if level == "focused":
        return
    run("python3", "checks/push_test.py")
    for script in ("lint", "typecheck", "check:tracking", "check:public-site"):
        run("yarn", script)
    if level == "full" or any(f.startswith(("src/", "scripts/", "netlify/", "package.json",
                                           "yarn.lock", "tailwind.config")) for f in files):
        for script in ("check:investment-retirement", "check:developer-cli-docs",
                       "check:developer-auth", "test:developer-cli-release",
                       "check:developer-cli-release"):
            run("yarn", script)
        with TemporaryDirectory() as out:
            run("yarn", "tailwindcss", "-i", "./src/assets/css/tailwind.css",
                "-o", str(Path(out) / "output.css"), "--minify")
