#!/usr/bin/python3
"""Fabric script that distributes an archive to web servers"""
from fabric.api import env, put, run
import os

env.hosts = ['3.82.229.182', '184.72.108.191']
env.user = 'ubuntu'


def do_deploy(archive_path):
    """Distributes an archive to the web servers"""
    if not os.path.exists(archive_path):
        return False

    try:
        file_name = os.path.basename(archive_path)
        folder = file_name.split(".")[0]
        release = "/data/web_static/releases/{}".format(folder)

        put(archive_path, "/tmp/{}".format(file_name))
        run("mkdir -p {}/".format(release))
        run("tar -xzf /tmp/{} -C {}/".format(file_name, release))
        run("rm /tmp/{}".format(file_name))
        run("mv {}/web_static/* {}/".format(release, release))
        run("rm -rf {}/web_static".format(release))
        run("rm -rf /data/web_static/current")
        run("ln -s {}/ /data/web_static/current".format(release))
        print("New version deployed!")
        return True
    except Exception:
        return False
