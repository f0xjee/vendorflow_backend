import requests
from yaml import safe_load
from .models import Shop, Category, Product, ProductInfo, Parameter, ProductParameter


def import_shop(url, user_id):
    response = requests.get(url)
    data = safe_load(response.content)

    shop, _ = Shop.objects.get_or_create(
        name=data['shop'],
        defaults={'user_id': user_id}
    )

    if shop.user_id != user_id:
        raise PermissionError("Вы не владелец этого магазина")

    for category in data['categories']:
        cat_obj, _ = Category.objects.get_or_create(
            id=category['id'],
            name=category['name']
        )
        cat_obj.shops.add(shop)

    for item in data['goods']:
        product, _ = Product.objects.get_or_create(
            name=item['name'],
            category_id=item['category']
        )

        product_info, _ = ProductInfo.objects.get_or_create(
            product=product,
            shop=shop,
            external_id=item['id'],
            defaults={
                'model': item['model'],
                'price': item['price'],
                'price_rrc': item['price_rrc'],
                'quantity': item['quantity'],
            }
        )

        for name, value in item['parameters'].items():
            param, _ = Parameter.objects.get_or_create(name=name)
            ProductParameter.objects.get_or_create(
                product_info=product_info,
                parameter=param,
                value=value
            )