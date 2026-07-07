from __future__ import annotations

from typing import List

class file_node:
    def __init__(self, name: str, is_file: bool, children: list[file_node]) -> None:
        self.name = name
        self.is_file = is_file
        self.children = children


class FileSystem:
    filesystem: file_node
    def __init__(self) -> None:
        self.filesystem = file_node("/", False, [])

    def ls(self, path: str) -> List[str]:
        current_fs = self.filesystem
        for node in path.split("/"):
            if node == current_fs.name:
                current_fs = current_fs[node]
        output = []
        for child in current_fs.children:
            output.append(child.name)
        return output

    def mkdir(self, path: str) -> None:
        pass

    def addContentToFile(self, filePath: str, content: str) -> None:
        pass

    def readContentFromFile(self, filePath: str) -> str:
        pass
