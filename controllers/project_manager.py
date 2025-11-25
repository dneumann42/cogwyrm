import json
import os
from pathlib import Path


def get_app_config_path(app_name):
    xdg_config_home = os.environ.get("XDG_CONFIG_HOME")
    if xdg_config_home and os.path.isabs(xdg_config_home):
        config_home = Path(xdg_config_home)
    else:
        config_home = Path.home() / ".config"
    if os.name == 'nt':
        app_data = os.environ.get("APPDATA")
        if app_data and os.path.isabs(app_data):
            config_home = Path(app_data)
        else:
            config_home = Path.home() / "AppData" / "Roaming"
    app_config_path = config_home / app_name
    return app_config_path


class ProjectManager:
    def __init__(self):
        self.config_file_path = get_app_config_path("cogwyrm") / "projects.json"
        self.projects = []

    def read(self):
        """ Loads all project in project config """
        if not self.config_file_path.exists():
            return
        with open(self.config_file_path, "r") as f:
            self.projects = json.load(f)

    def write(self):
        """ Write all project to project config """
        with open(self.config_file_path, "w") as f:
            json.dump(self.projects, f)
