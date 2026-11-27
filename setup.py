from setuptools import setup, find_packages

setup(
    name="nuclearbomb",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "requests",
        "beautifulsoup4",
        "scapy",
        "nmap",
        "mechanize",
        "bs4",
        "colorama",
        "tqdm"
    ],
    entry_points={
        'console_scripts': [
            'nuclearbomb=nuclearbomb.cli:main',
        ],
    },
    author="Your Name",
    author_email="your@email.com",
    description="A comprehensive ultra hacking tool for cybersecurity.",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/nuclearbomb",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
)