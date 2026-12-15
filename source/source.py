import decman

from minimum_viable import MinimumViableModule
from unclassified import UnclassifiedModule

# IMPORTANT: add "as _" to prevent ruff from removing them
import greeter as _
import shell as _
import system_root as _


from audio import AudioModule
from c import CModule
from camera import CameraModule
from davinci_resolve import DaVinciResolveModule
from desktop_apps import DesktopAppsModule
from fonts import FontsModule
from gaming import GamingModule
from latex_typst import LatexTypstModule
from libs_drivers import LibsDriversModule
from locale_ import LocaleModule
from network import NetworkModule
from printer import PrinterModule
from programming import ProgrammingModule
from python import PythonModule
from remote_fs import RemoteFSModule
from terminal_apps import TerminalAppsModule
from video import VideoModule
from vim import VimModule
from wayland import WaylandModule
from x11 import X11Module

decman.execution_order = [
    'files',
    'pacman',
    'aur',
    # "flatpak",
    'systemd',
]

decman.modules += [
    MinimumViableModule(),
    UnclassifiedModule(),
    AudioModule(),
    CameraModule(),
    CModule(),
    DaVinciResolveModule(),
    DesktopAppsModule(),
    FontsModule(),
    GamingModule(),
    LatexTypstModule(),
    LibsDriversModule(),
    LocaleModule(),
    NetworkModule(),
    PythonModule(),
    PrinterModule(),
    ProgrammingModule(),
    RemoteFSModule(),
    TerminalAppsModule(),
    VideoModule(),
    VimModule(),
    WaylandModule(),
    X11Module(),
]

if __name__ == '__main__':
    import subprocess

    print('Manual config override: installing all aur packages with yay')

    packages = set()
    for module in decman.modules:
        try:
            packages = packages.union(module.aur_pkgs())
        except AttributeError:
            pass

    subprocess.run(['yay', '-Syu', *packages])
