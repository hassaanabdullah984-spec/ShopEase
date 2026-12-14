
import re
from urllib.parse import urlparse

from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.paginator import Paginator

from bson import ObjectId
from bson.errors import InvalidId
from pymongo.errors import PyMongoError

from .db import db, client
from .authentication import register_user, login_user


# ==================================================
# COMMON HELPERS
# ==================================================

def is_logged_in(request):
    return bool(request.session.get("user_id"))


def is_admin(request):
    return (
        is_logged_in(request)
        and request.session.get("role") == "admin"
    )


def is_customer(request):
    return (
        is_logged_in(request)
        and request.session.get("role") == "customer"
    )


def valid_email(email):

    if not isinstance(email, str):
        return False

    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    return (
        len(email) <= 254
        and bool(re.fullmatch(pattern, email))
    )


def valid_password(password):

    if len(password) < 8 or len(password) > 128:
        return False, "Password must be between 8 and 128 characters."

    if not re.search(r"[A-Z]", password):
        return False, "Password must contain an uppercase letter."

    if not re.search(r"[a-z]", password):
        return False, "Password must contain a lowercase letter."

    if not re.search(r"[0-9]", password):
        return False, "Password must contain a number."

    if not re.search(r"[^A-Za-z0-9]", password):
        return False, "Password must contain a special character."

    return True, ""


# ==================================================
# CUSTOMER REGISTRATION
# BACKEND VALIDATION + MONGODB
# ==================================================

def register(request):

    if is_logged_in(request):
        return redirect("home")

    if request.method == "POST":

        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")
        confirm_password = request.POST.get("confirm_password", "")

        # REQUIRED FIELDS
        if not username or not email or not password or not confirm_password:

            messages.error(
                request,
                "All fields are required."
            )

            return redirect("register")

        # PASSWORD CONFIRMATION
        if password != confirm_password:

            messages.error(
                request,
                "Passwords do not match."
            )

            return redirect("register")

        # CREATE CUSTOMER ACCOUNT
        try:

            success, message = register_user(
                username=username,
                email=email,
                password=password,
                role="customer"
            )

            if success:

                messages.success(
                    request,
                    "Your account has been created successfully! Please login."
                )

                return redirect("login")

            messages.error(request, message)

            return redirect("register")

        except PyMongoError as error:

            print("Registration error:", error)

            messages.error(
                request,
                "Database error. Please try again."
            )

            return redirect("register")

    return render(request, "shop/register.html")


# ==================================================
# CUSTOMER LOGIN
# ==================================================

def login(request):

    if request.session.get("user_id"):
        return redirect("home")

    if request.method == "POST":

        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")

        if not email or not password:

            messages.error(
                request,
                "Email and password are required."
            )

            return redirect("login")

        if len(email) > 254 or not valid_email(email):

            messages.error(
                request,
                "Please enter a valid email."
            )

            return redirect("login")

        if len(password) > 128:

            messages.error(
                request,
                "Invalid email or password."
            )

            return redirect("login")

        try:

            user = login_user(email, password)

            if not user:

                messages.error(
                    request,
                    "Invalid email or password."
                )

                return redirect("login")

            role = user.get("role")

            if role not in ("admin", "customer"):

                messages.error(
                    request,
                    "Invalid account role. Contact the administrator."
                )

                return redirect("login")

            # CLEAR OLD SESSION
            request.session.flush()

            # CREATE NEW SESSION
            request.session["user_id"] = str(user["_id"])
            request.session["username"] = user.get("username", "")
            request.session["role"] = role
            request.session["cart"] = {}

            messages.success(
                request,
                "Welcome to ShopEase!"
            )

            if role == "admin":
                return redirect("admin_dashboard")

            return redirect("home")

        except PyMongoError as error:

            print("Login error:", error)

            messages.error(
                request,
                "Database connection error. Please try again."
            )

            return redirect("login")

    return render(request, "shop/login.html")


# ==================================================
# LOGOUT
# ==================================================

def logout(request):

    request.session.flush()

    messages.success(
        request,
        "Logged out successfully."
    )

    return redirect("home")


# ==================================================
# HOME PAGE
# PUBLIC PRODUCT BROWSING
# MONGODB PAGINATION
# ==================================================

def home(request):

    product_filter = {
        "catalog": True
    }

    try:

        page_size = 10

        total_products = db.products.count_documents(
            product_filter
        )

        paginator = Paginator(
            range(total_products),
            page_size
        )

        page_obj = paginator.get_page(
            request.GET.get("page", 1)
        )

        skip_count = (page_obj.number - 1) * page_size

        products = list(
            db.products.find(
                product_filter,
                {
                    "_id": 1,
                    "sku": 1,
                    "name": 1,
                    "brand": 1,
                    "category": 1,
                    "price": 1,
                    "stock": 1,
                    "description": 1,
                    "features": 1,
                    "specifications": 1,
                    "warranty": 1,
                    "rating": 1,
                    "image": 1,
                    "tags": 1
                }
            )
            .sort("name", 1)
            .skip(skip_count)
            .limit(page_size)
        )

        for product in products:

            product["product_id"] = str(product["_id"])

            product.setdefault("brand", "ShopEase")
            product.setdefault(
                "description",
                "Explore this quality product from ShopEase."
            )
            product.setdefault("features", [])
            product.setdefault("specifications", {})
            product.setdefault("warranty", "Not specified")
            product.setdefault("rating", 0)
            product.setdefault("image", "")
            product.setdefault("stock", 0)

        print("Catalogue products found:", total_products)
        print("Products displayed:", len(products))

        return render(
            request,
            "shop/home.html",
            {
                "products": products,
                "page_obj": page_obj,
                "username": request.session.get("username"),
                "role": request.session.get("role"),
                "page": page_obj.number,
                "total_pages": paginator.num_pages,
                "total_products": total_products
            }
        )

    except PyMongoError as error:

        print("MongoDB Home Error:", error)

        messages.error(
            request,
            "Unable to load products. Please try again."
        )

        return render(
            request,
            "shop/home.html",
            {
                "products": [],
                "page_obj": None,
                "username": request.session.get("username"),
                "role": request.session.get("role"),
                "page": 1,
                "total_pages": 0,
                "total_products": 0
            }
        )


# ==================================================
# ADMIN DASHBOARD
# MONGODB AGGREGATION REPORTS
# ==================================================

def admin_dashboard(request):

    if not is_logged_in(request):
        return redirect("login")

    if not is_admin(request):
        messages.error(request, "Admin access required.")
        return redirect("home")

    try:

        products = list(
            db.products.find().sort("name", 1).limit(100)
        )

        orders = list(
            db.orders.find().sort("_id", -1).limit(20)
        )

        for product in products:
            product["product_id"] = str(product["_id"])

        total_products = db.products.count_documents({})
        total_orders = db.orders.count_documents({})

        total_customers = db.users.count_documents({
            "role": "customer"
        })

        # CATEGORY-WISE PRODUCT REPORT

        category_report = list(
            db.products.aggregate([

                {
                    "$match": {
                        "catalog": True,
                        "price": {"$gt": 0}
                    }
                },

                {
                    "$group": {
                        "_id": "$category",
                        "totalProducts": {"$sum": 1},
                        "averagePrice": {"$avg": "$price"},
                        "totalStock": {"$sum": "$stock"}
                    }
                },

                {
                    "$sort": {
                        "totalProducts": -1
                    }
                }

            ])
        )

        # CATEGORY-WISE SALES REPORT

        sales_report = list(
            db.orders.aggregate([

                {
                    "$match": {
                        "items.0": {"$exists": True}
                    }
                },

                {
                    "$unwind": "$items"
                },

                {
                    "$lookup": {
                        "from": "products",
                        "localField": "items.productId",
                        "foreignField": "_id",
                        "as": "product"
                    }
                },

                {
                    "$unwind": "$product"
                },

                {
                    "$group": {
                        "_id": "$product.category",

                        "totalSold": {
                            "$sum": "$items.quantity"
                        },

                        "totalRevenue": {
                            "$sum": "$items.subtotal"
                        },

                        "totalOrders": {
                            "$sum": 1
                        }
                    }
                },

                {
                    "$sort": {
                        "totalRevenue": -1
                    }
                }

            ])
        )

        for item in category_report:
            item["category"] = item.get(
                "_id",
                "Uncategorized"
            )

        for item in sales_report:
            item["category"] = item.get(
                "_id",
                "Uncategorized"
            )

        # TOTAL REVENUE

        revenue_result = list(
            db.orders.aggregate([
                {
                    "$group": {
                        "_id": None,
                        "total": {
                            "$sum": "$totalAmount"
                        }
                    }
                }
            ])
        )

        total_revenue = (
            revenue_result[0]["total"]
            if revenue_result else 0
        )

        return render(
            request,
            "shop/admin_dashboard.html",
            {
                "products": products,
                "orders": orders,
                "total_products": total_products,
                "total_orders": total_orders,
                "total_customers": total_customers,
                "total_revenue": total_revenue,
                "category_report": category_report,
                "sales_report": sales_report
            }
        )

    except PyMongoError as error:

        print("Admin dashboard error:", error)

        messages.error(
            request,
            "Could not load admin dashboard."
        )

        return redirect("home")


# ==================================================
# ADD TO CART
# ==================================================

def add_to_cart(request, product_id):

    if request.method != "POST":
        return redirect("home")

    if not is_customer(request):
        messages.error(
            request,
            "Please log in as a customer to purchase."
        )
        return redirect("login")

    try:

        product = db.products.find_one({
            "_id": ObjectId(product_id),
            "catalog": True
        })

    except (InvalidId, TypeError, PyMongoError):

        messages.error(request, "Invalid product.")
        return redirect("home")

    if not product:
        messages.error(request, "Product not found.")
        return redirect("home")

    cart = request.session.get("cart", {})

    current_quantity = int(cart.get(product_id, 0))

    if current_quantity + 1 > product.get("stock", 0):
        messages.error(request, "Not enough stock available.")
        return redirect("home")

    cart[product_id] = current_quantity + 1

    request.session["cart"] = cart
    request.session.modified = True

    messages.success(request, "Product added to cart!")

    return redirect("home")


# ==================================================
# VIEW CART
# ==================================================

def view_cart(request):

    if not is_customer(request):
        return redirect("login")

    cart = request.session.get("cart", {})

    cart_items = []
    grand_total = 0

    try:

        for product_id, quantity in cart.items():

            try:
                quantity = int(quantity)

                if quantity < 1:
                    continue

                product = db.products.find_one({
                    "_id": ObjectId(product_id),
                    "catalog": True
                })

            except (InvalidId, TypeError, ValueError):
                continue

            if not product:
                continue

            product["product_id"] = product_id
            product["quantity"] = quantity
            product["subtotal"] = product["price"] * quantity

            grand_total += product["subtotal"]

            cart_items.append(product)

    except PyMongoError:
        messages.error(request, "Could not load your cart.")

    return render(
        request,
        "shop/cart.html",
        {
            "cart_items": cart_items,
            "cart_products": cart_items,
            "total": grand_total,
            "grand_total": grand_total
        }
    )


# ==================================================
# UPDATE CART
# ==================================================

def update_cart(request, product_id):

    if request.method != "POST":
        return redirect("cart")

    if not is_customer(request):
        return redirect("login")

    cart = request.session.get("cart", {})

    if product_id not in cart:
        messages.error(request, "Product is not in your cart.")
        return redirect("cart")

    try:
        quantity = int(request.POST.get("quantity", 1))

        if quantity < 1:
            messages.error(request, "Quantity must be at least 1.")
            return redirect("cart")

        product = db.products.find_one({
            "_id": ObjectId(product_id),
            "catalog": True
        })

    except (ValueError, InvalidId, TypeError):

        messages.error(request, "Invalid quantity or product.")
        return redirect("cart")

    except PyMongoError:

        messages.error(request, "Database connection error.")
        return redirect("cart")

    if not product:

        messages.error(request, "Product not found.")

    elif quantity > product.get("stock", 0):

        messages.error(
            request,
            "Requested quantity exceeds available stock."
        )

    else:

        cart[product_id] = quantity

        request.session["cart"] = cart
        request.session.modified = True

        messages.success(request, "Cart updated successfully.")

    return redirect("cart")


# ==================================================
# REMOVE FROM CART
# ==================================================

def remove_from_cart(request, product_id):

    if request.method != "POST":
        return redirect("cart")

    if not is_customer(request):
        return redirect("login")

    cart = request.session.get("cart", {})

    cart.pop(product_id, None)

    request.session["cart"] = cart
    request.session.modified = True

    messages.success(request, "Product removed from cart.")

    return redirect("cart")


# ==================================================
# CHECKOUT
# MONGODB MULTI-DOCUMENT TRANSACTION
# ==================================================

def checkout(request):

    if not is_customer(request):
        return redirect("login")

    cart = request.session.get("cart", {})

    if not cart:
        messages.error(request, "Your cart is empty.")
        return redirect("cart")

    if request.method == "POST":

        try:

            total_amount = 0
            order_items = []

            with client.start_session() as session:

                with session.start_transaction():

                    for product_id, quantity in cart.items():

                        quantity = int(quantity)

                        if quantity < 1:
                            raise ValueError(
                                "Invalid product quantity."
                            )

                        object_id = ObjectId(product_id)

                        product = db.products.find_one(
                            {
                                "_id": object_id,
                                "catalog": True
                            },
                            session=session
                        )

                        if not product:
                            raise ValueError(
                                "A product is no longer available."
                            )

                        result = db.products.update_one(
                            {
                                "_id": object_id,
                                "catalog": True,
                                "stock": {"$gte": quantity}
                            },
                            {
                                "$inc": {"stock": -quantity}
                            },
                            session=session
                        )

                        if result.modified_count != 1:
                            raise ValueError(
                                "Insufficient stock for "
                                + product["name"]
                            )

                        subtotal = product["price"] * quantity
                        total_amount += subtotal

                        order_items.append({
                            "productId": object_id,
                            "productName": product["name"],
                            "quantity": quantity,
                            "price": product["price"],
                            "subtotal": subtotal
                        })

                    order = {
                        "userId": ObjectId(
                            request.session["user_id"]
                        ),
                        "username": request.session.get("username"),
                        "items": order_items,
                        "totalAmount": total_amount,
                        "status": "Confirmed"
                    }

                    db.orders.insert_one(
                        order,
                        session=session
                    )

            request.session["cart"] = {}
            request.session["last_order_total"] = total_amount
            request.session.modified = True

            messages.success(
                request,
                "Your order has been placed successfully!"
            )

            return redirect("order_success")

        except (
            ValueError,
            InvalidId,
            TypeError,
            PyMongoError
        ) as error:

            print("Checkout error:", error)
            messages.error(request, str(error))
            return redirect("cart")

    # GET: SHOW CHECKOUT CONFIRMATION PAGE

    cart_items = []
    grand_total = 0

    try:

        for product_id, quantity in cart.items():

            quantity = int(quantity)

            product = db.products.find_one({
                "_id": ObjectId(product_id),
                "catalog": True
            })

            if not product:
                raise ValueError("A product is unavailable.")

            product["product_id"] = product_id
            product["quantity"] = quantity
            product["subtotal"] = product["price"] * quantity

            grand_total += product["subtotal"]
            cart_items.append(product)

    except (
        InvalidId,
        ValueError,
        TypeError,
        PyMongoError
    ) as error:

        messages.error(request, str(error))
        return redirect("cart")

    return render(
        request,
        "shop/checkout.html",
        {
            "cart_products": cart_items,
            "grand_total": grand_total
        }
    )


# ==================================================
# ORDER SUCCESS
# ==================================================

def order_success(request):

    if not is_customer(request):
        return redirect("login")

    total = request.session.pop("last_order_total", None)

    if total is None:

        messages.info(
            request,
            "No recent order confirmation was found."
        )

        return redirect("home")

    return render(
        request,
        "shop/order_success.html",
        {
            "total": total
        }
    )


# ==================================================
# ADMIN: MANAGE PRODUCTS
# ==================================================

def manage_products(request):

    if not is_logged_in(request):
        return redirect("login")

    if not is_admin(request):
        messages.error(request, "Admin access required.")
        return redirect("home")

    try:

        products = list(
            db.products.find().sort("name", 1)
        )

        for product in products:
            product["product_id"] = str(product["_id"])

        return render(
            request,
            "shop/manage_products.html",
            {
                "products": products
            }
        )

    except PyMongoError as error:

        print("Manage products error:", error)
        messages.error(request, "Could not load products.")
        return redirect("admin_dashboard")


# ==================================================
# ADMIN: ADD PRODUCT
# ==================================================

def add_product(request):

    if not is_logged_in(request):
        return redirect("login")

    if not is_admin(request):
        messages.error(request, "Admin access required.")
        return redirect("home")

    if request.method == "POST":

        name = request.POST.get("name", "").strip()
        category = request.POST.get("category", "").strip()
        description = request.POST.get("description", "").strip()
        image = request.POST.get("image", "").strip()

        errors = []

        if len(name) < 3 or len(name) > 100:
            errors.append(
                "Product name must be between 3 and 100 characters."
            )

        if name and re.search(r"\d", name):
            errors.append(
                "Product name cannot contain numbers."
            )

        if not category or len(category) > 50:
            errors.append(
                "Please enter a valid category."
            )

        if len(description) > 1000:
            errors.append(
                "Description cannot exceed 1000 characters."
            )

        if image:

            parsed_url = urlparse(image)

            if (
                parsed_url.scheme not in ("http", "https")
                or not parsed_url.netloc
            ):
                errors.append(
                    "Please enter a valid image URL."
                )

        try:

            price = float(request.POST.get("price", ""))

            if price <= 0 or price > 10000000:
                errors.append(
                    "Invalid product price."
                )

        except (ValueError, TypeError):

            price = 0
            errors.append(
                "Please enter a valid price."
            )

        try:

            stock = int(request.POST.get("stock", ""))

            if stock < 0 or stock > 1000000:
                errors.append(
                    "Invalid stock quantity."
                )

        except (ValueError, TypeError):

            stock = 0
            errors.append(
                "Please enter a valid stock quantity."
            )

        if errors:

            for error in errors:
                messages.error(request, error)

            return redirect("add_product")

        product = {
            "name": name,
            "category": category,
            "price": price,
            "stock": stock,
            "description": description,
            "image": image,
            "catalog": True,
            "seeded": False
        }

        try:

            db.products.insert_one(product)

            messages.success(
                request,
                "Product added successfully!"
            )

            return redirect("manage_products")

        except PyMongoError as error:

            print("Add product error:", error)

            messages.error(
                request,
                "Database error. Product was not saved."
            )

    return render(
        request,
        "shop/add_product.html"
    )


# ==================================================
# ADMIN: DELETE PRODUCT
# ==================================================

def delete_product(request, product_id):

    if not is_logged_in(request):
        return redirect("login")

    if not is_admin(request):
        messages.error(request, "Admin access required.")
        return redirect("home")

    if request.method != "POST":
        return redirect("manage_products")

    try:

        result = db.products.delete_one({
            "_id": ObjectId(product_id)
        })

        if result.deleted_count == 1:
            messages.success(
                request,
                "Product deleted successfully!"
            )
        else:
            messages.error(request, "Product not found.")

    except (InvalidId, TypeError):

        messages.error(request, "Invalid product ID.")

    except PyMongoError:

        messages.error(
            request,
            "Database error. Could not delete product."
        )

    return redirect("manage_products")


# ==================================================
# PRODUCT DETAILS PAGE
# ==================================================

def product_detail(request, product_id):

    try:

        product = db.products.find_one({
            "_id": ObjectId(product_id),
            "catalog": True
        })

        if not product:
            messages.error(request, "Product not found.")
            return redirect("home")

        product["product_id"] = str(product["_id"])

        product.setdefault("brand", "ShopEase")
        product.setdefault(
            "description",
            "No description available."
        )
        product.setdefault("features", [])
        product.setdefault("specifications", {})
        product.setdefault("warranty", "Not specified")
        product.setdefault("rating", 0)
        product.setdefault("image", "")
        product.setdefault("stock", 0)

        return render(
            request,
            "shop/product_detail.html",
            {
                "product": product
            }
        )

    except (InvalidId, TypeError):

        messages.error(request, "Invalid product ID.")
        return redirect("home")

    except PyMongoError as error:

        print("Product details error:", error)

        messages.error(
            request,
            "Unable to load product details."
        )

        return redirect("home")
