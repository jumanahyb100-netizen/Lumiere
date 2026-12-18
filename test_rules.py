from rules import is_product_suitable


def test_is_product_suitable_main_compatible() -> None:
    # Arrange
    user_skin_type = "oily"
    product_skin_types = ["oily", "combination"]
    user_allergies: list[str] = []
    product_ingredients = ["niacinamide", "glycerin"]

    # Act
    result = is_product_suitable(
        user_skin_type,
        product_skin_types,
        user_allergies,
        product_ingredients,
    )

    # Assert
    assert result is True


def test_is_product_suitable_main_incompatible_skin_type() -> None:
    # Arrange
    user_skin_type = "dry"
    product_skin_types = ["oily"]
    user_allergies: list[str] = []
    product_ingredients = ["salicylic acid"]

    # Act
    result = is_product_suitable(
        user_skin_type,
        product_skin_types,
        user_allergies,
        product_ingredients,
    )

    # Assert
    assert result is False


def test_is_product_suitable_special_allergy_case_insensitive() -> None:
    # Arrange
    user_skin_type = "sensitive"
    product_skin_types = ["sensitive", "dry"]
    user_allergies = ["Fragrance"]
    product_ingredients = ["water", "FRAGRANCE", "panthenol"]

    # Act
    result = is_product_suitable(
        user_skin_type,
        product_skin_types,
        user_allergies,
        product_ingredients,
    )

    # Assert
    assert result is False


def test_is_product_suitable_special_invalid_skin_type_edge() -> None:
    # Arrange
    user_skin_type = "unknown"
    product_skin_types = ["oily"]
    user_allergies: list[str] = []
    product_ingredients = ["ceramides"]

    # Act
    result = is_product_suitable(
        user_skin_type,
        product_skin_types,
        user_allergies,
        product_ingredients,
    )

    # Assert
    assert result is False