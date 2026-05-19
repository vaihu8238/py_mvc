class ProductView:

    def menu(self):
        print("\n===== SHOP MENU =====")
        print("1 Add Product")
        print("2 View Products")
        print("3 Delete Product")
        print("4 Exit")


    def show_products(self,products):

        print("\n--- Product List ---")

        for p in products:
            print("ID:",p[0],"Name:",p[1],"Price:",p[2],"Qty:",p[3])