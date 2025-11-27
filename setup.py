from setuptools import setup, find_packages

setup(
    name="simple-python-app",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "requests>=2.25.0",
    ],
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-cov>=2.0",
            "black>=21.0",
            "flake8>=3.9",
            "mypy>=0.910",
            "pylint>=2.10",
            "bandit>=1.7",
        ]
    },
    python_requires=">=3.8",
)
