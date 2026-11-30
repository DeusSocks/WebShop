from parse import Parse
from orm import ORM

parse_data = Parse("https://killprice24.ru/products?keyword=dyson")
data = parse_data.get_products()
print(data)
orm_obj = ORM()
orm_obj.add_product_all(data)