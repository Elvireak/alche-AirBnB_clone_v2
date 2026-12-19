#!/usr/bin/python3
"""Fabric script that creates and distributes an archive"""
from fabric.api import env
do_pack = __import__('1-pack_web_static').do_pack
do_deploy = __import__('2-do_deploy_web_static').do_deploy

env.hosts = ['3.82.229.182', '184.72.108.191']
env.user = 'ubuntu'
archive = None


def deploy():
    """Creates and distributes an archive to the web servers"""
    global archive
    if archive is None:
        archive = do_pack()
    if archive is None:
        return False
    return do_deploy(archive)
