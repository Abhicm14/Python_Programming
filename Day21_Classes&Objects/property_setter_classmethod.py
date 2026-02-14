class Product:
    store_name = "Python Store"
    total_products = 0
    
    def __init__(self, name, price):
        self.name = name
        self.__price = price
        Product.total_products += 1
    
    # GETTER: Read price
    @property
    def price(self):
        return self.__price
    
    # SETTER: Set price with validation
    @price.setter
    def price(self, value):
        if value < 0:
            print("Price cannot be negative!")
        else:
            self.__price = value
    
    # CLASS METHOD: Get total products
    @classmethod
    def get_total(cls):
        return cls.total_products


p1 = Product("Laptop", 1000)
print(p1.price)
p1.price = 1200          
p1.price = -500      
print(Product.get_total())

'''
    What you want	        Decorator	                                Purpose
--------------------------------------------------------------------------------------------------
    Read data	            @property	                            Get the value
    Write/Update data	    @name.setter	                        Set the value (with validation)
    Read-only	            @property only (no setter)	            Can read but not change
    Write-only	            @name.setter only (return "hidden")	    Can set but not see real value
'''