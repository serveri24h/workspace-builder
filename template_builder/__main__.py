import os
from cli.build_docker_compose import build_docker_file
from cli.build_directory import build_directory

# Get dírectories
EXCDIR = os.getcwd()
CURDIR = os.path.dirname(__file__)
os.chdir(CURDIR)

# Setup Environment
os.environ["PROJECT_BUILD_DIR"] = CURDIR
os.environ["PROJECT_PATH"] = EXCDIR

# Build Docker compose file
build_docker_file(CURDIR)
build_directory(EXCDIR, CURDIR)