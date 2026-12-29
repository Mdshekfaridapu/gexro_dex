import ctypes
import platform

from pathlib import Path


class CoreService:

    def __init__(self):

        self.library = self.load_library()

        self.library.gexro_get_version.restype = ctypes.c_char_p

        self.library.gexro_add.argtypes = [
            ctypes.c_int,
            ctypes.c_int
        ]

        self.library.gexro_add.restype = ctypes.c_int

    def load_library(self):

        root = Path(__file__).resolve().parents[2]
        build_dir = root / "build"

        system = platform.system()

        if system == "Windows":
            filenames = ["gexro_core.dll"]

        elif system == "Darwin":
            filenames = ["libgexro_core.dylib"]

        else:
            filenames = ["libgexro_core.so"]

        search_dirs = [
            build_dir,
            build_dir / "Debug",
            build_dir / "Release"
        ]

        for directory in search_dirs:

            for filename in filenames:

                path = directory / filename

                if path.exists():
                    return ctypes.CDLL(str(path))

        raise FileNotFoundError(
            "Gexro Core library not found. Build the C project first."
        )

    def get_version(self):

        version = self.library.gexro_get_version()

        return version.decode("utf-8")

    def add(self, a, b):

        return self.library.gexro_add(a, b)

def Adde():
    print("Someething changes")