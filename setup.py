from setuptools import setup, find_packages

setup(
    name='asci-draw',
    version='1.0.0',
    description='A CLI tool to draw ASCII art images to the terminal',
    author='Your Name',
    py_modules=['asci_draw'],
    entry_points={
        'console_scripts': [
            'asci-draw=asci_draw:main',
        ],
    },
    python_requires='>=3.6',
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.6',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
    ],
)
