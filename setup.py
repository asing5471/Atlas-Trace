from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="atlastrace",
    version="0.1.0",
    description="Agentless network topology mapper and exposure scoring tool.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Sokolov",
    license="MIT",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    include_package_data=True,
    install_requires=[
        "scapy>=2.5.0",
        "python-nmap>=0.7.1",
        "netaddr>=1.3.0",
        "networkx>=3.2.1",
        "pydantic>=2.7.0",
        "fastapi>=0.115.0",
        "uvicorn>=0.30.0",
        "orjson>=3.10.0",
        "websockets>=12.0",
        "aiohttp>=3.10.0",
        "importlib-metadata>=7.0.0",
        "rich>=13.7.0",
        "click>=8.1.7",
        "psutil>=5.9.8",
    ],
    entry_points={
        "console_scripts": [
            "atlastrace=atlastrace.cli:main",
        ]
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Security",
        "Topic :: System :: Networking",
    ],
    python_requires=">=3.10",
)
