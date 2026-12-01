from django.urls import path
from . import views

urlpatterns = [
    path("", views.base, name="base"),
    path("admin_home", views.admin_home, name="admin_home"),
    path("user_home", views.user_home, name="user_home"),
    path("register", views.register, name="register"),
    path("login_fn", views.login_fn, name="login_fn"),
    path("add_categories", views.add_categories, name="add_categories"),
    path("logout_fn", views.logout_fn, name="logout_fn"),
    path("view_categories", views.view_categories, name="view_categories"),
    path(
        "delete_categories/<int:id>", views.delete_categories, name="delete_categories"
    ),
    path("add_product", views.add_product, name="add_product"),
    path("view_product", views.view_product, name="view_product"),
    path("delete_product/<int:id>", views.delete_product, name="delete_product"),
    path("edit_product/<int:id>", views.edit_product, name="edit_product"),
    path("view_users", views.view_users, name="view_users"),
    path("delete_users/<int:id>", views.delete_users, name="delete_users"),
    path("user_profile/<int:id>", views.user_profile, name="user_profile"),
    path("profile_update/<int:id>", views.profile_update, name="profile_update"),
    path("shop", views.shop, name="shop"),
    path("add_to_cart", views.add_to_cart, name="add_to_cart"),
    path("cart", views.cart, name="cart"),
    path("increment", views.increment, name="increment"),
    path("decrement", views.decrement, name="decrement"),
    path("cart_item_delete", views.cart_item_delete, name="cart_item_delete"),
    path("cart_total", views.cart_total, name="cart_total"),
    path("cart_count", views.cart_count, name="cart_count"),
    path("product_card/<int:id>", views.product_card, name="product_card"),
    path("aboutus", views.aboutus, name="aboutus"),
    path("about_us", views.about_us, name="about_us"),
    path("contact", views.contact, name="contact"),
    path("checkout", views.checkout, name="checkout"),
]
