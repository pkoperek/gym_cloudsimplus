from setuptools import setup, find_packages

setup(
    name='gym_cloudsimplus',
    version='0.6.0',
    install_requires=['gym==0.15.7', 'py4j==0.10.9.1', 'numpy==1.18.5'],
    packages=find_packages()
)
