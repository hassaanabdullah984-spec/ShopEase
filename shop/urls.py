
from django.urls import path
from . import views


urlpatterns = [

    # ==============================================
    # HOME PAGE
    # ==============================================

    path(
        "",
        views.home,
        name="home"
    ),

    # ==============================================
    # AUTHENTICATION
    # ==============================================

    path(
        "register/",
        views.register,
        name="register"
    ),

    path(
        "login/",
        views.login,
        name="login"
    ),

    path(
        "logout/",
        views.logout,
        name="logout"
    ),

    # ==============================================
    # ADMIN DASHBOARD
    # ==============================================

    path(
        "admin-dashboard/",
        views.admin_dashboard,
        name="admin_dashboard"
    ),

    # ==============================================
    # PRODUCT MANAGEMENT
    # ==============================================

    path(
        "admin-products/",
        views.manage_products,
        name="manage_products"
    ),

    path(
        "admin-products/add/",
        views.add_product,
        name="add_product"
    ),

    path(
        "admin-products/delete/<str:product_id>/",
        views.delete_product,
        name="delete_product"
    ),

    # ==============================================
    # PRODUCT DETAILS
    # ==============================================

    path(
        "product/<str:product_id>/",
        views.product_detail,
        name="product_detail"
    ),

    # ==============================================
    # SHOPPING CART
    # ==============================================

    path(
        "add-to-cart/<str:product_id>/",
        views.add_to_cart,
        name="add_to_cart"
    ),

    path(
        "cart/",
        views.view_cart,
        name="cart"
    ),

    path(
        "update-cart/<str:product_id>/",
        views.update_cart,
        name="update_cart"
    ),

    path(
        "remove-from-cart/<str:product_id>/",
        views.remove_from_cart,
        name="remove_from_cart"
    ),

    # ==============================================
    # CHECKOUT
    # ==============================================

    path(
        "checkout/",
        views.checkout,
        name="checkout"
    ),

    # ==============================================
    # ORDER CONFIRMATION
    # ==============================================

    path(
        "order-success/",
        views.order_success,
        name="order_success"
    ),

]
