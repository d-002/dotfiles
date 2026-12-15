import decman
import subprocess
from decman import File
from decman.plugins import pacman, aur

from common import HOMES


class CameraModule(decman.Module):
    def __init__(self):
        super().__init__('desktop_apps')

    @pacman.packages
    def pacman_pkgs(self) -> set[str]:
        return {
            'android-tools',
            'simde', # required to build droidcam-obs-plugin
        }

    @aur.packages
    def aur_pkgs(self) -> set[str]:
        return {
            'droidcam-obs-plugin',
        }
