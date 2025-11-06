"""
Setup configuration for AI Model Benchmarking Suite
Makes the package installable via pip
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README for long description
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding='utf-8')

setup(
    name="ai-benchmark-suite",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Automated benchmarking suite for deep learning models",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/ai-benchmark-suite",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
    ],
    python_requires=">=3.8",
    install_requires=[
        "torch>=2.0.0",
        "torchvision>=0.15.0",
        "transformers>=4.30.0",
        "pynvml>=11.5.0",
        "psutil>=5.9.0",
        "numpy>=1.24.0",
        "pandas>=2.0.0",
        "matplotlib>=3.7.0",
        "seaborn>=0.12.0",
        "plotly>=5.14.0",
        "tqdm>=4.65.0",
        "pyyaml>=6.0",
        "jsonschema>=4.17.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.3.0",
            "pytest-benchmark>=4.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "ai-benchmark=src.cli:main",
        ],
    },
    scripts=["main.py", "view_dashboard.py"],
    include_package_data=True,
    package_data={
        "": ["*.yaml", "*.md", "*.txt"],
    },
    keywords="benchmark, deep-learning, performance, AI, machine-learning, GPU, pytorch",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/ai-benchmark-suite/issues",
        "Source": "https://github.com/yourusername/ai-benchmark-suite",
        "Documentation": "https://github.com/yourusername/ai-benchmark-suite/blob/main/README.md",
    },
)
