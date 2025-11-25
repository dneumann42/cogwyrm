from dataclasses import dataclass
from enum import Enum


class Vcs:
    def __init__(self, repo_dir: str):
        self.repo_dir = repo_dir

    def clone(self, url: str):
        pass


class Git(Vcs):
    def __init__(self, repo_dir: str):
        super().__init__(repo_dir)

    def clone(self, url: str):
        pass


class VcsKind(Enum):
    GIT = Git.__name__


def get_vcs(vcs: VcsKind, repo_dir: str) -> Vcs:
    match vcs:
        case VcsKind.GIT:
            return Git(repo_dir)
    raise ValueError(f"Unknown VCS: {vcs}")


@dataclass
class Project:
    name: str
    remoteUrl: str
    vcs: VcsKind
