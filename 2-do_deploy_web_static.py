#!/usr/bin/python3
"""Fabric script that distributes an archive to web servers"""
from fabric.api import env, put, run, settings
import os

env.hosts = ['3.82.229.182', '184.72.108.191' ]
env.user = 'ubuntu'


def do_deploy(archive_path):
    """Distributes an archive to the web servers"""
    if not os.path.exists(archive_path):
        return False

    file_name = os.path.basename(archive_path)
    name = file_name.split(".")[0]
    release = "/data/web_static/releases/{}".format(name)

    try:
        with settings(warn_only=True):
            if put(archive_path, "/tmp/{}".format(file_name)).failed:
                return False
            cmds = [
                "mkdir -p {}/".format(release),
                "tar -xzf /tmp/{} -C {}/".format(file_name, release),
                "rm /tmp/{}".format(file_name),
                "mv {}/web_static/* {}/".format(release, release),
                "rm -rf {}/web_static".format(release),
                "rm -rf /data/web_static/current",
                "ln -s {}/ /data/web_static/current".format(release),
            ]
            for cmd in cmds:
                if run(cmd).failed:
                    return False
        print("New version deployed!")
        return True
    except Exception:
        return False
