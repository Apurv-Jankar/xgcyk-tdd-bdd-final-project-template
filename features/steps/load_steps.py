
######################################################################
# Copyright 2016, 2023 John J. Rofrano. All Rights Reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
######################################################################

"""
Product Steps

Steps file for products.feature
"""

import requests
from behave import given

# HTTP Return Codes
HTTP_200_OK = 200
HTTP_201_CREATED = 201
HTTP_204_NO_CONTENT = 204


@given('the following products')
def step_impl(context):
    """Delete all Products and load new ones"""

    # Delete all existing products
    rest_endpoint = f"{context.base_url}/products"

    context.resp = requests.get(rest_endpoint)
    assert context.resp.status_code == HTTP_200_OK

    for product in context.resp.json():
        context.resp = requests.delete(
            f"{rest_endpoint}/{product['id']}"
        )
        assert context.resp.status_code == HTTP_204_NO_CONTENT

    # Load products from the feature table
    for row in context.table:
        product = {
            "name": row["name"],
            "description": row["description"],
            "price": row["price"],
            "available": row["available"].lower() == "true",
            "category": row["category"].upper()
        }

        context.resp = requests.post(
            rest_endpoint,
            json=product
        )

        assert context.resp.status_code == HTTP_201_CREATED, (
            f"Could not create product: {product}. "
            f"Response: {context.resp.text}"
        )
