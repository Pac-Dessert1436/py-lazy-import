import unittest
from lazy_import import LazyImport


class TestLazyImport(unittest.TestCase):
    def test_lazy_import(self):
        # Create a LazyImport instance for the 'math' module
        lazy_math = LazyImport('math')

        # Ensure that the module is not imported yet
        self.assertIsNone(lazy_math._module)

        # Access an attribute to trigger the import
        result = lazy_math.sqrt(16)

        # Ensure that the module is now imported
        self.assertIsNotNone(lazy_math._module)
        self.assertEqual(result, 4.0)

    def test_dir_method(self):
        # Create a LazyImport instance for the 'math' module
        lazy_math = LazyImport('math')

        # Ensure that the module is not imported yet
        self.assertIsNone(lazy_math._module)

        # Call dir() to trigger the import
        attributes = dir(lazy_math)

        # Ensure that the module is now imported and attributes are returned
        self.assertIsNotNone(lazy_math._module)
        self.assertIn('sqrt', attributes)

    def test_thread_safety(self):
        # Create a LazyImport instance for the 'math' module
        lazy_math = LazyImport('math')

        # Ensure that the module is not imported yet
        self.assertIsNone(lazy_math._module)

        # Access an attribute from multiple threads to test thread safety
        import threading

        def access_sqrt():
            result = lazy_math.sqrt(25)
            self.assertEqual(result, 5.0)

        threads = [threading.Thread(target=access_sqrt) for _ in range(10)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()

        # Ensure that the module is now imported
        self.assertIsNotNone(lazy_math._module)


if __name__ == '__main__':
    unittest.main()
