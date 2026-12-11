#!/usr/bin/python3
"""Fabric script that generates a .tgz archive from web_static"""
from fabric.api import local
from datetime import datetime
import os


def do_pack():
    """Creates a .tgz archive from the web_static folder"""
    try:
        now = datetime.now().strftime("%Y%m%d%H%M%S")
        os.makedirs("versions", exist_ok=True)
        path = "versions/web_static_{}.tgz".format(now)
        print("Packing web_static to {}".format(path))
        local("tar -cvzf {} web_static".format(path))
        size = os.path.getsize(path)
        print("web_static packed: {} -> {}Bytes".format(path, size))
        return path
    except Exception:
        return None
