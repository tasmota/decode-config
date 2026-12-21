import sys
from importlib import import_module

# Share the script's module state rather than copying its globals.
_script = import_module('decode-config')
if __name__ == '__main__':
    _script.main()
else:
    sys.modules[__name__] = _script
