from model.product_model import ProductModel
from views.product_view import ProductView

class ProductController:

    def __init__(self):
        self.model = ProductModel()
        self.view = ProductView()


    def run(self):

        while True:

            self.view.menu()
            choice = input("Enter choice: ")

            if choice=="1":
                name=input("Product name: ")
                price=input("Price: ")
                qty=input("Quantity: ")

                self.model.add_product(name,price,qty)


            elif choice=="2":
                products=self.model.get_products()
                self.view.show_products(products)


            elif choice=="3":
                pid=input("Enter product id: ")
                self.model.delete_product(pid)


            elif choice=="4":
                break