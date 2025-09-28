from .local.build_docker_compose import build_docker_file
from .local.build_directory import build_directory
from .local.build_server import build_django_server

def run_local(exec_dir, builder_dir):
    build_docker_file(builder_dir)
    build_directory(exec_dir, builder_dir)
    build_django_server(exec_dir, builder_dir)

def main(*args, **kwargs):
    run_local(*args, **kwargs)