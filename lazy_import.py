from importlib import import_module
from typing import Any, Optional
from threading import Lock


class LazyImport:
    """
    Imports a module lazily. Useful when the module is large and you want to delay its 
    import until it is actually used.
    """

    def __init__(self, mod_name: str, pkg_name: Optional[str] = None) -> None:
        """
        :param mod_name: The name of the module to import.
        :type mod_name: str
        :param pkg_name: The name of the package to import the module from.
        :type pkg_name: Optional[str]
        """
        self._mod_name: str = mod_name
        self._pkg_name: Optional[str] = pkg_name
        self._module: Any = None
        self._lock: Lock = Lock()

    def __getattr__(self, attr: str) -> Any:
        if self._module is None:
            with self._lock:
                if self._module is None:
                    self._module = import_module(self._mod_name, self._pkg_name)
        return getattr(self._module, attr)

    def __dir__(self) -> list[str]:
        if self._module is None:
            with self._lock:
                if self._module is None:
                    self._module = import_module(self._mod_name, self._pkg_name)
        return dir(self._module)
