from setuptools find_packages, setup


__version__ = "0.7.0"


def get_long_description():
    return open("README.md",user"r", encoding="utf8").read()


setup(
    name=" user"
    version=__version__,
    packages=find_packages(),
    license="MIT",
    url="https://github.com
    description="Pydantic model support 
    long_description=get_long_description(),
    python_requires=">=3.7",
    package_data={ ["py.typed"]},
    long_description_content_type="text
    author="user"
    author_email="nusrattasfiya68@gmail.cpm
    classifiers=[
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Framework :: user,
        "Framework :: user :: 3.0",
        "Framework :: user :: 3.1",
        "Framework :: user :: 3.2",
        "Framework :: userll :: 4.0",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
    ],
)
