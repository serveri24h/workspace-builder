import os
from cli.main import main

# Get dírectories
EXCDIR = os.getcwd()
CURDIR = os.path.dirname(__file__)

# Setup Environment
os.environ["PROJECT_BUILD_DIR"] = CURDIR
os.environ["PROJECT_PATH"] = EXCDIR

# Build Docker compose file
main(EXCDIR, CURDIR)