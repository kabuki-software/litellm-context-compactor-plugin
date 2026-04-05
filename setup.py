from setuptools import setup, find_packages

setup(
    name="litellm-context-compactor-plugin",
    version="0.1.0",
    py_modules=["litellm_context_compactor_plugin"],
    packages=find_packages(),
    package_data={
        "": ["scripts/*.py", "lib/*.py"],
    },
    include_package_data=True,
    python_requires=">=3.8",
    install_requires=["litellm>=1.0.0"],
)
