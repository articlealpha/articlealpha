from setuptools import setup, find_packages

setup(
    name="articlealpha",
    version="0.1.0",
    author="ArticleAlpha",
    author_email="info@articlealpha.com",
    description="Python client for ArticleAlpha Wikipedia-based market attention data.",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/articlealpha/articlealpha",
    packages=find_packages(),
    install_requires=[
        "pandas",
        "requests",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Office/Business :: Financial :: Investment",
    ],
    python_requires='>=3.6',
)
