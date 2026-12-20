# `py-lazy-import`: Lazy-import Utility for Python

## Description
A lightweight utility module for Python, allowing you to import modules lazily. Useful when the module is large and you want to delay its import until it is actually used. 

The module implements a thread-safe lazy loading mechanism that imports the module only when an attribute from it is accessed for the first time.

> **Update on December 21, 2026**: Added `__dir__` method to the `LazyImport` class within the module, along with `testfile.py` for unit testing.

## Features
- Thread-safe implementation using locks
- Memory efficient by delaying module loading
- Simple and intuitive API
- Compatible with both standalone modules and packages

## Installation

### From Source
```bash
git clone https://github.com/Pac-Dessert1436/py-lazy-import.git
cd py-lazy-import
cp lazy_import.py /your/project/directory/
```

> **Optional**: Run the unit tests to ensure the module works as expected:
> ```bash
> python testfile.py
> ```

### Direct Download
Simply download the `lazy_import.py` file and add it to your project.

## Usage

### Basic Usage
```python
from lazy_import import LazyImport

# Create a lazy import for the numpy module
numpy = LazyImport('numpy')

# The module is not loaded yet
print("Module not loaded yet")

# Now the module gets imported when we access an attribute
arr = numpy.array([1, 2, 3, 4])  # numpy is imported here
print(arr)

# Subsequent accesses use the already loaded module
zeros = numpy.zeros((3, 3))
print(zeros)
```

### Importing from Packages
```python
from lazy_import import LazyImport

# Import a submodule from a package
json_utils = LazyImport('.utils', 'json')  # Equivalent to 'from json import utils'
pathlib_path = LazyImport('pathlib.Path')   # Import specific class

# Use them as usual
path = pathlib_path('/home/user/documents')
```

### Practical Example
```python
from lazy_import import LazyImport

# Lazy load heavy modules
torch = LazyImport('torch')
pandas = LazyImport('pandas')
matplotlib = LazyImport('matplotlib.pyplot')

def analyze_data():
    # torch is only imported when this function is called
    tensor = torch.tensor([1, 2, 3])
    
    # pandas is imported here
    df = pandas.DataFrame({'data': [1, 2, 3]})
    
    # matplotlib is imported here
    matplotlib.plot(df['data'])
    matplotlib.show()
    
    return df

# Heavy modules are not loaded until analyze_data() is called
print("Script loaded, but heavy modules not imported yet")
result = analyze_data()  # Modules are imported here
```

## API Reference

### `LazyImport(mod_name, pkg_name=None)`
Creates a lazy import object.

#### Parameters:
- `mod_name` (str): The name of the module to import
- `pkg_name` (str, optional): The name of the package to import the module from

#### Methods:
- `__getattr__(attr)` - Gets an attribute from the imported module, triggering import if necessary

## Thread Safety
The `LazyImport` class is thread-safe and uses locks to prevent race conditions during module import in multi-threaded environments.

## License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.