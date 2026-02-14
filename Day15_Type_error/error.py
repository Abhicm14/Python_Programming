#Python Error Types

'''
1. SyntaxError
   → Raised when Python code has invalid syntax.
   Example: if True print("Hi")  # Missing colon

2. NameError
   → Raised when a variable/function name is not defined.
   Example: print(x)  # x is not defined

3. IndexError
   → Raised when accessing an index that is out of range in a list or similar.
   Example: my_list = [1, 2]; print(my_list[5])

4. ModuleNotFoundError
   → Raised when a module cannot be found during import.
   Example: import nonexistingmodule

5. AttributeError
   → Raised when an invalid attribute is accessed on an object.
   Example: "hello".push()  # Strings don’t have 'push'

6. KeyError
   → Raised when a dictionary key is not found.
   Example: my_dict = {"a": 1}; print(my_dict["b"])

7. TypeError
   → Raised when an operation is applied to an inappropriate type.
   Example: "2" + 2

8. ImportError
   → Raised when an import fails (could be due to various reasons).
   Example: from math import cube  # No 'cube' in math

9. ValueError
   → Raised when a function gets an argument of right type but wrong value.
   Example: int("abc")

10. ZeroDivisionError
   → Raised when dividing a number by zero.
   Example: 10 / 0
'''