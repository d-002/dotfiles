import decman
import subprocess
from decman import File
from decman.plugins import pacman, aur, systemd

from common import HOMES


class PrinterModule(decman.Module):
    def __init__(self):
        super().__init__('desktop_apps')

    @pacman.packages
    def pacman_pkgs(self) -> set[str]:
        return {
            'avahi',
            'cups',
        }

    @aur.packages
    def aur_pkgs(self) -> set[str]:
        return {
            'brlaser',
        }

    @systemd.units
    def units(self) -> set[str]:
        return {
            'avahi-daemon',
            'cups',
        }
