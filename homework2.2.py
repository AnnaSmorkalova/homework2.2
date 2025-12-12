with open("recipes.txt", encoding="utf-8") as f:
    cook_book = {}

    while True:
        name_dish = f.readline().strip()
        if name_dish == '':
            break

        num_ingredients = int(f.readline().strip())
        ingredients_list = []

        for i in range(num_ingredients):
            ingredient_name, quantity, measure = f.readline().strip().split(
                ' | ')
            ingredients_dict = {'ingredient_name': ingredient_name,
                                'quantity': int(quantity), 'measure': measure}
            ingredients_list.append(ingredients_dict)

        cook_book[name_dish] = ingredients_list
        f.readline()


def get_shop_list_by_dishes(dishes, person_count):
    shop_list = {}
    for dish in dishes:
        if dish in cook_book:
            ingredients = cook_book[dish]

            for ingredient in ingredients:
                name = ingredient['ingredient_name']
                ing_quantity = ingredient['quantity']
                ing_measure = ingredient['measure']

                total_quantity = ing_quantity * person_count

                if name in shop_list:
                    shop_list[name]['quantity'] += total_quantity
                else:
                    shop_list[name] = {
                        'measure': ing_measure,
                        'quantity': total_quantity
                    }
    return shop_list


#  Пример:
result = get_shop_list_by_dishes(['Фахитос', 'Омлет'], 3)
print(result)