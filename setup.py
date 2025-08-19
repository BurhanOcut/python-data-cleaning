from setuptools import find_packages, setup

setup(
    name="data-processor",
    version="0.1.0",
    description="A data cleaning and manipulation tool using pandas",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="Burhan",
    author_email="your.email@example.com",
    url="https://github.com/BurhanOcut/python-data-cleaning",
    license="MIT",
    packages=find_packages(),
    install_requires=[
        "pandas>=2.1.0",
        "pyarrow>=14.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-cov>=4.1.0",
            "black>=23.12.0",
            "flake8>=6.1.0",
            "isort>=5.13.0",
            "faker>=20.1.0",
        ]
    },
    python_requires=">=3.8",
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
)
