import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from controllers.product_controller import ProductController

app = ProductController()
app.run()