def is_product_suitable(
    user_skin_type,
    product_skin_types,
    user_allergies,
    product_ingredients
):
    valid_skin_types = [
        "oily", "dry", "normal",
        "combination", "sensitive"
    ]

    if not isinstance(user_skin_type, str):
        return False

    if user_skin_type not in valid_skin_types:
        return False

    for items in [
        product_skin_types,
        user_allergies,
        product_ingredients
    ]:
        if not isinstance(items, list):
            return False

        if not all(isinstance(x, str) for x in items):
            return False

    if user_skin_type not in product_skin_types:
        return False

    for allergy in user_allergies:
        if allergy.lower() in [
            ingredient.lower()
            for ingredient in product_ingredients
        ]:
            return False

    return True
