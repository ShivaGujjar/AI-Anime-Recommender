"""
Setup configuration file for the ANIME-RECOMMENDER package.
This file defines the package metadata and dependencies for installation.
"""

# Import setuptools functions for package setup
from setuptools import setup, find_packages

# Read requirements from requirements.txt file
# This ensures all dependencies are automatically included during installation
with open("requirements.txt") as f:
    requirements = f.read().splitlines()

# Configure package setup with metadata and dependencies
setup(
    name="ANIME-RECOMMENDER",  # Package name used for pip install
    version="0.1",  # Current version of the package
    author="Sudhanshu",  # Package author name
    packages=find_packages(),  # Automatically discover and include all Python packages in the project
    install_requires=requirements,  # List of dependencies required to run this package
)

