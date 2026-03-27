from pydantic import BaseModel, Field, AnyUrl
from typing import Annotated, Literal, Optional, List
from uuid import UUID


class Product(BaseModel):
    id: UUID
    sku: Annotated[
        str, 
        Field(
            min_length=6,
            max_length=30,
            title="SKU",
            description="Stock Keeping Unit",
            examples=["734-hjd-378-3dm"]
        ),
    ]
    name: Annotated[
        str, 
        Field(
            min_length=3,
            max_length=80,
            title="Product Name",
            description="Readable product name (3-80 chars).",
            examples=["Xiaomi Model Pro"],
        ),
    ]
    description: Annotated[
        str,
        Field(max_length=200, description="Short product description"),
    ]
    category: Annotated[
        str,
        Field(
            min_length=3,
            max_length=30,
            description="Category like mobiles/laptops/electronics/accessories",
            example=["mobiles", "laptops"],
        ),
    ]
    brand: Annotated[
        str,
        Field(min_length=2, max_length=40, example=["Xiaomi", "Apple"]),
    ]
    price: Annotated[float, Field(gt=0, strict=True, description="Base price(INR)")]
    currency: Literal["INR"] = "INR"
    discount_percentage: Annotated[
        int,
        Field(ge=0, le=90, description="Discount in percent (0-90)"),
    ] = 0
    stock: Annotated[int, Field(ge=0, description="Available stock (>=0)")]
    is_active: Annotated[bool, Field(description="Is product active?")]
    rating: Annotated[
        float,
        Field(ge=0, le=5, strict=True, description="Rating out of 5"),
    ]
    tags:Annotated[
        Optional[List[str]],
        Field(default=None, max_length=10, description="Up to 10 tags")
    ]
    image_urls: Annotated[
        List[AnyUrl],
        Field(min_length=1, description="Atleast 1 image url"),
    ]