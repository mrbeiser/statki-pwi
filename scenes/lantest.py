import shutil
import subprocess
import sys
from pathlib import Path

from scenes.scene import Scene
from globalconfig import *

class LanTest(Scene):
    def __init__(self, manager):
        super().__init__(manager)
        self.buttons = []
        self.ROOT = Path(__file__).parent.parent
        self.runModule("lan.server")
        # uwaga wymaga wpisania ip servera w globalconfig.py

        #player1
        self.runModule("lan.client")
        #player2
        self.runModule("lan.client")

    def handle_event(self, event):
        for b in self.buttons:
            b.handle_event(event)

    def draw(self, screen):
        screen.fill("black")
        for b in self.buttons:
            b.draw(screen)


    def runModule(self, module):
        cmd = [sys.executable, "-m", module]
        #obsluga windowsa i linuxa, imagine macos
        if sys.platform == "win32":
            subprocess.Popen(
                cmd,
                cwd=self.ROOT,
                creationflags=getattr(subprocess, "CREATE_NEW_CONSOLE", 0))
            return
        for term in ("x-terminal-emulator",  "gnome-terminal", "konsole", "xterm"):
            path = shutil.which(term)
            if path:
                flag = "--" if term == "gnome-terminal" else "-e"
                subprocess.Popen([path, flag, *cmd], cwd=self.ROOT)
                return
