from setuptools import setup, find_namespace_packages

setup(
    name="agent_c-tools",
    packages=find_namespace_packages(include=["agent_c.*"]),
    package_dir={'': 'src'},
    package_data={
        'agent_c_tools.tools.markdown_to_html_report.templates': [
            '*.html',
            '*.js',
            '*.css'
        ]
    },
    include_package_data=True,
    author="Centric Consulting",
    author_email="donavan.stanley@centricconsulting.com",
    description="Reference toolsets for Agent C.",
    long_description=open('README.md').read(),
    long_description_content_type="text_iter/markdown",
    url="https://github.com/centricconsulting/agent_c",
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.12',
    install_requires=[
        "agent_c-core",
        "pyyaml",
        "playwright",
    ]

)

