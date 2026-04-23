from setuptools import setup

setup(
    name="minq5",
    version="0.1.0",
    description=(
        "Python translation of MINQ5: bound-constrained indefinite "
        "quadratic programming via coordinate searches and LDL^T rank-1 updates"
    ),
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/POptUS/MINQ",
    author="POptUS: Practical Optimization Using Structure",
    author_email="poptus@mcs.anl.gov",
    license="MIT",
    py_modules=[
        "minqsw",
        "getalp",
        "ldldown",
        "ldlup",
        "ldlrk1",
        "pr01",
    ],
    python_requires=">=3.7",
    install_requires=[
        "numpy",
        "scipy",
    ],
    extras_require={
        "dev": ["ipdb"],
    },
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Topic :: Scientific/Engineering :: Mathematics",
    ],
)
