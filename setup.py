from setuptools import setup, find_packages

setup(
    name="GridGame",
    version="1.0.0-beta.1",
    packages=find_packages(),
    install_requires=[],
    author="BAG Studios",
    author_email="gafutb@outlook.com",
    description="A simple text-based grid game engine in Python",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/FireballGIT/GridGame",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: Apache 2.0 License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.8',
)