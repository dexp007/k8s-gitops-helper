from setuptools import setup, find_packages

setup(
    name="k8s-gitops-helper",
    version="0.1.0",
    description="Kubernetes GitOps Helper - Generate K8s manifests from YAML config",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    include_package_data=True,
    package_data={
        "k8s_gitops_helper": ["templates/*.j2"],
    },
    install_requires=[
        "Jinja2>=3.1.0",
        "PyYAML>=6.0",
    ],
    entry_points={
        "console_scripts": [
            "k8s-gitops-helper=k8s_gitops_helper.cli:main",
        ],
    },
    python_requires=">=3.8",
)
