#!/usr/bin/env python3
"""Add an action to the Nautilus context-menu to open current location in Zed.

Place in ~/.local/share/nautilus-python/extensions/ and make executable.
"""

# Last one was needed, might be all of them:
# sudo apt-get install python3-nautilus
# sudo apt-get --reinstall install python3-gi
# sudo apt install libcairo2-dev libxt-dev libgirepository-2.0-dev
# sudo apt install libpython3.12-dev

import subprocess

from gi.repository import GObject, Nautilus


class OpenInZed(GObject.GObject, Nautilus.MenuProvider):
    def open(self, _, files):
        cmd = ["zed", "-n"] + [file.get_location().get_path() for file in files]
        subprocess.Popen(cmd)

    # Handle right-click on selection
    def get_file_items(self, files):
        menu_item = Nautilus.MenuItem(name="Open in Zed", label=f"Open selection ({len(files)}) in Zed")
        menu_item.connect('activate', self.open, files)
        return menu_item,

    # Handle right-click on background (empty space)
    def get_background_items(self, current_folder):
        menu_item = Nautilus.MenuItem(name="Open location in Zed", label="Open location in Zed")
        menu_item.connect('activate', self.open, [current_folder])
        return menu_item,
