"""Custom exceptions for the shipping estimator API."""
from fastapi import HTTPException


class ShippingEstimatorException(Exception):
    """Base exception class."""
    def __init__(self, message, status_code=500, error_code="INTERNAL_ERROR", details=None):
        self.message = message
        self.status_code = status_code
        self.error_code = error_code
        self.details = details or {}
        super().__init__(self.message)


class EntityNotFoundException(ShippingEstimatorException):
    def __init__(self, entity_type, entity_id):
        super().__init__(
            message=f"{entity_type} with ID '{entity_id}' not found",
            status_code=404,
            error_code="ENTITY_NOT_FOUND",
            details={"entity_type": entity_type, "entity_id": entity_id}
        )


class SellerNotFoundException(EntityNotFoundException):
    def __init__(self, seller_id):
        super().__init__("Seller", seller_id)


class CustomerNotFoundException(EntityNotFoundException):
    def __init__(self, customer_id):
        super().__init__("Customer", customer_id)


class WarehouseNotFoundException(EntityNotFoundException):
    def __init__(self, warehouse_id):
        super().__init__("Warehouse", warehouse_id)


class ProductNotFoundException(EntityNotFoundException):
    def __init__(self, product_id):
        super().__init__("Product", product_id)


class NoWarehousesAvailableException(ShippingEstimatorException):
    def __init__(self):
        super().__init__(
            message="No warehouses available",
            status_code=404,
            error_code="NO_WAREHOUSES"
        )


class ProductSellerMismatchException(ShippingEstimatorException):
    def __init__(self, product_id, seller_id, actual_seller_id):
        super().__init__(
            message=f"Product '{product_id}' belongs to seller '{actual_seller_id}', not '{seller_id}'",
            status_code=400,
            error_code="PRODUCT_SELLER_MISMATCH"
        )


class UnsupportedDeliveryLocationException(ShippingEstimatorException):
    def __init__(self, customer_id, reason="Location not serviceable"):
        super().__init__(
            message=f"Delivery to customer '{customer_id}' not supported: {reason}",
            status_code=400,
            error_code="UNSUPPORTED_LOCATION"
        )


class InvalidWeightException(ShippingEstimatorException):
    def __init__(self, weight_value):
        super().__init__(
            message=f"Invalid weight: '{weight_value}'",
            status_code=400,
            error_code="INVALID_WEIGHT"
        )


def raise_http_exception(exc):
    """Convert custom exception to HTTPException."""
    raise HTTPException(
        status_code=exc.status_code,
        detail={"error_code": exc.error_code, "message": exc.message, "details": exc.details}
    )
