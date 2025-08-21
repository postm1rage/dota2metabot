import importlib
import pkgutil

from . import *  # чтобы python видел файлы как пакет

routers = []

# автоимпорт всех модулей в папке
for loader, module_name, is_pkg in pkgutil.iter_modules(__path__):
    module = importlib.import_module(f".{module_name}", package=__package__)
    if hasattr(module, "router"):
        routers.append(module.router)