from django.shortcuts import render, redirect
from .models import *
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib import auth
from django.http import JsonResponse
import re
from django.contrib.auth.decorators import login_required

# Create your views here.


def base(request):
    return render(request, "base.html")


@login_required(login_url="login_fn")
def admin_home(request):
    return render(request, "admin/admin_home.html")


@login_required(login_url="login_fn")
def user_home(request):
    return render(request, "user/user_home.html")


def register(request):

    pas_pattern = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*[0-9])(?=.*[@$!%*?&]).{8,}$"
    phn_pattern = r"^[0-9]{10}$"
    mail_pattern = r"^[a-zA-Z0-9][a-zA-Z0-9._%+-]*@[a-zA-Z0-9-]+(?:\.[a-zA-Z0-9-]+)+$"

    if request.method == "POST":
        fname = request.POST["fname"].strip().title()
        lname = request.POST["lname"].strip().title()
        uname = request.POST["uname"].strip().lower()
        phone = request.POST["phone"].strip()
        gender = request.POST["gender"]
        age = request.POST["age"].strip()
        profile = request.FILES.get("profile")
        email = request.POST["email"].strip().lower()
        pas = request.POST["pas"].strip()
        cpas = request.POST["cpas"].strip()
        type = request.POST["type"]

        if not fname.isalpha():
            messages.error(request, "Enter a valid first name")
        elif not lname.isalpha():
            messages.error(request, "Enter a valid last name")
        elif not uname.isalnum():
            messages.error(request, "Username should contain only letters and numbers")
        elif CustomUser.objects.filter(username=uname).exists():
            messages.error(request, "Username already exists")
        elif not re.fullmatch(phn_pattern, phone):
            messages.error(request, "Enter a valid 10 digit phone number")
        elif CustomUser.objects.filter(phone=phone).exists():
            messages.error(request, "Phone no. already exists")
        elif not gender:
            messages.error(request, "Select a gender")
        elif not age.isdigit() or not (18 <= int(age) <= 100):
            messages.error(request, "Age must be greater 18 ")
        elif not profile:
            messages.error(request, "Please upload a profile image")
        elif not re.fullmatch(mail_pattern, email):
            messages.error(request, "Enter a valid email address")
        elif not email.endswith("@gmail.com"):
            messages.error(request, "Only Gmail addresses are allowed")
        elif CustomUser.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
        elif not re.fullmatch(pas_pattern, pas):
            messages.error(
                request,
                "Password must contain 8 characters, uppercase, lowercase, number and special character",
            )
        elif pas != cpas:
            messages.error(request, "Password does not match")
        else:
            CustomUser.objects.create_user(
                first_name=fname,
                last_name=lname,
                username=uname,
                phone=phone,
                gender=gender,
                age=age,
                email=email,
                password=pas,
                profile=profile,
                user_type=type,
            )
            messages.success(request, "User registration successfully!")
            return redirect("login_fn")
        return redirect("register")
    return render(request, "public/register.html")


def login_fn(request):

    if request.method == "POST":

        uname = request.POST["uname"].strip().lower()
        pas = request.POST["pas"]

        if not uname:
            messages.error(request, "Enter your username")

        elif not pas:
            messages.error(request, "Enter your password")

        else:
            user = authenticate(username=uname, password=pas)

            if user is not None:

                auth.login(request, user)

                if user.user_type == 2:
                    return redirect("user_home")
                else:
                    return redirect("admin_home")

            else:
                messages.error(request, "Invalid username or password")

        return render(request, "public/login_page.html")

    return render(request, "public/login_page.html")


@login_required(login_url="login_fn")
def logout_fn(request):
    auth.logout(request)
    messages.success(request, "You are logouted ")
    return redirect("login_fn")


@login_required(login_url="login_fn")
def add_categories(request):
    user = request.user.id
    if request.method == "POST":
        cat = request.POST["cat"].strip().title()
        des = request.POST["des"].strip()
        if not cat or not des:
            messages.error(request, "Category or Description must not be empty")
        elif Categories.objects.filter(Category=cat).exists():
            messages.error(request, "Category already exist")
        else:
            Categories.objects.create(user_id=user, Category=cat, description=des)
            messages.success(request, "New Category Added")
            return redirect("view_categories")
        return redirect("add_categories")
    return render(request, "admin/add_categories.html")


@login_required(login_url="login_fn")
def view_categories(request):
    details = Categories.objects.all()
    return render(request, "admin/view_categories.html", {"details": details})


@login_required(login_url="login_fn")
def delete_categories(request, id):
    info = Categories.objects.get(id=id)
    info.delete()
    messages.success(request, "Category Deleted")
    return redirect("view_categories")


@login_required(login_url="login_fn")
def add_product(request):
    cat = Categories.objects.all()
    user = request.user
    if request.method == "POST":
        name = request.POST["name"].strip().title()
        des = request.POST["des"].strip()
        brand = request.POST["brand"].strip().title()
        c = request.POST["c"]
        image = request.FILES.get("image")
        qty = request.POST["qty"]
        price = request.POST["price"].strip()

        if not name:
            messages.error(request, "Enter a valid product name")
        elif Products.objects.filter(name=name).exists():
            messages.error(request, "Product already exists")
        elif not des:
            messages.error(request, "Description must not be empty")
        elif not brand:
            messages.error(request, "Brand must not be empty")
        elif not c:
            messages.error(request, "Select a category")
        elif not image:
            messages.error(request, "Image must not be empty")
        elif not qty.isdigit() or int(qty) <= 0:
            messages.error(request, "Enter a quantity")
        elif not price or float(price) <= 0:
            messages.error(request, "Enter the Price ")
        else:
            cid = Categories.objects.get(id=c)
            Products.objects.create(
                name=name,
                description=des,
                brand=brand,
                category=cid,
                quantity=qty,
                price=price,
                user=user,
                image=image,
            )
            messages.success(request, "New Product Added")
            return redirect("view_product")
        return redirect("add_product")
    return render(request, "admin/add_product.html", {"cat": cat})


@login_required(login_url="login_fn")
def view_product(request):
    details = Products.objects.all()
    return render(request, "admin/view_product.html", {"details": details})


@login_required(login_url="login_fn")
def edit_product(request, id):

    cat = Categories.objects.all()
    details = Products.objects.get(id=id)

    if request.method == "POST":
        name = request.POST["name"].strip().title()
        des = request.POST["des"].strip()
        brand = request.POST["brand"].strip().title()
        c = request.POST["c"]
        image = request.FILES.get("image")
        qty = request.POST["qty"]
        price = request.POST["price"].strip()

        if not name:
            messages.error(request, "Enter a valid product name")
        elif Products.objects.filter(name=name).exclude(id=id).exists():
            messages.error(request, "Product already exists")
        elif not des:
            messages.error(request, "Description must not be empty")
        elif not brand:
            messages.error(request, "Brand must not be empty")
        elif not c:
            messages.error(request, "Select a category")
        elif not qty.isdigit() or int(qty) <= 0:
            messages.error(request, "Enter a quantity")
        elif not price or float(price) <= 0:
            messages.error(request, "Enter the Price ")
        else:
            cid = Categories.objects.get(id=c)
            details.name = name
            details.description = des
            details.brand = brand
            details.category = cid
            details.quantity = qty
            details.price = price
            if image:
                details.image = image
            details.save()
            messages.success(request, "Product updated")
            return redirect("view_product")
        return redirect("edit_product", id=id)

    return render(request, "admin/edit_product.html", {"cat": cat, "details": details})


@login_required(login_url="login_fn")
def delete_product(request, id):
    info = Products.objects.get(id=id)
    info.delete()
    messages.success(request, "deleted")
    return redirect("view_product")


@login_required(login_url="login_fn")
def view_users(request):
    x = not 1
    details = CustomUser.objects.filter(is_staff=x)
    return render(request, "admin/view_users.html", {"details": details})


@login_required(login_url="login_fn")
def delete_users(request, id):
    info = CustomUser.objects.get(id=id)
    info.delete()
    messages.success(request, "User Deleted")
    return redirect("view_users")


@login_required(login_url="login_fn")
def user_profile(request, id):
    details = CustomUser.objects.get(id=id)
    return render(request, "user/user_profile.html", {"details": details})


@login_required(login_url="login_fn")
def profile_update(request, id):
    details = CustomUser.objects.get(id=id)
    phn_pattern = r"^[0-9]{10}$"
    mail_pattern = r"^[a-zA-Z0-9][a-zA-Z0-9._%+-]*@[a-zA-Z0-9-]+(?:\.[a-zA-Z0-9-]+)+$"

    if request.method == "POST":

        fname = request.POST["fname"].strip().title()
        lname = request.POST["lname"].strip().title()
        uname = request.POST["uname"].strip().lower()
        phone = request.POST["phone"].strip()
        gender = request.POST["gender"]
        age = request.POST["age"].strip()
        profile = request.FILES.get("profile")
        email = request.POST["email"].strip().lower()

        if not fname.isalpha():
            messages.error(request, "Enter a valid first name")
        elif not lname.isalpha():
            messages.error(request, "Enter a valid last name")
        elif not uname.isalnum():
            messages.error(request, "Username should contain only letters and numbers")
        elif CustomUser.objects.filter(username=uname).exclude(id=id).exists():
            messages.error(request, "Username already exists")
        elif not re.fullmatch(phn_pattern, phone):
            messages.error(request, "Enter a valid 10 digit phone number")
        elif CustomUser.objects.filter(phone=phone).exclude(id=id).exists():
            messages.error(request, "Phone no. already exists")
        elif not gender:
            messages.error(request, "Select a gender")
        elif not age.isdigit() or not (18 <= int(age) <= 100):
            messages.error(request, "Age must be greater 18 ")
        elif not re.fullmatch(mail_pattern, email):
            messages.error(request, "Enter a valid email address")
        elif not email.endswith("@gmail.com"):
            messages.error(request, "Only Gmail addresses are allowed")
        elif CustomUser.objects.filter(email=email).exclude(id=id).exists():
            messages.error(request, "Email already exists")
        else:
            details.first_name = fname
            details.last_name = lname
            details.username = uname
            details.phone = phone
            details.gender = gender
            details.age = age
            if profile:
                details.profile = profile
            details.email = email
            details.save()
            messages.success(request, "Profile updated")
            return redirect("user_profile", id=id)
        return redirect("profile_update", id=id)

    return render(request, "user/profile_update.html", {"details": details})


@login_required(login_url="login_fn")
def shop(request):
    cat = Categories.objects.all()
    product = Products.objects.all()
    c = request.GET.get("c")
    if c:
        product = Products.objects.filter(category_id=c)
    return render(request, "user/shop.html", {"cat": cat, "product": product})


@login_required(login_url="login_fn")
def add_to_cart(request):
    if request.method == "POST":
        user = request.user
        pid = request.POST.get("pid")
        cart = Cart.objects.filter(user=user, product_id=pid).first()
        if cart:
            cart.quantity += 1
            cart.save()
            msg = "Cart quantity updated!"
        else:
            Cart.objects.create(product_id=pid, user=user, quantity=1)
            msg = "Product added to cart!"
    return JsonResponse({"success": True, "msg": msg})


@login_required(login_url="login_fn")
def cart(request):
    user = request.user
    details = Cart.objects.filter(user=user)
    total = 0
    for cart in details:
        total += cart.product.price * cart.quantity

    tax = total * 2 / 100
    grand_total = total + tax

    return render(
        request,
        "user/cart.html",
        {"details": details, "total": total, "tax": tax, "grand_total": grand_total},
    )


@login_required(login_url="login_fn")
def increment(request):
    if request.method == "POST":
        user = request.user
        pid = request.POST.get("pid")
        cart = Cart.objects.filter(user=user, product_id=pid).first()
        if cart:
            cart.quantity += 1
            cart.save()
            msg = "Cart quantity updated!"
    return JsonResponse({"success": True, "msg": msg, "quantity": cart.quantity})


@login_required(login_url="login_fn")
def decrement(request):
    if request.method == "POST":
        user = request.user
        pid = request.POST.get("pid")
        cart = Cart.objects.filter(user=user, product_id=pid).first()
        if cart:
            if cart.quantity > 1:
                cart.quantity -= 1
                cart.save()
                quantity = cart.quantity
                msg = "Cart quantity updated!"
            else:
                cart.delete()
                quantity = 0
                msg = "Cart item Removed!"

    return JsonResponse({"success": True, "msg": msg, "quantity": quantity})


@login_required(login_url="login_fn")
def cart_item_delete(request):
    if request.method == "POST":
        user = request.user
        pid = request.POST.get("pid")
        cart = Cart.objects.filter(user=user, product_id=pid).first()
        if cart:
            cart.delete()
            msg = "Cart item Removed!"

    return JsonResponse({"success": True, "msg": msg, "quantity": 0})


@login_required(login_url="login_fn")
def cart_total(request):
    user = request.user
    details = Cart.objects.filter(user=user)

    total = 0
    for i in details:
        total += i.product.price * i.quantity

    tax = total * 2 / 100
    grand_total = total + tax

    return JsonResponse(
        {
            "total": total,
            "tax": tax,
            "grand_total": grand_total,
        }
    )


@login_required(login_url="login_fn")
def cart_count(request):

    user = request.user
    details = Cart.objects.filter(user=user)
    count = details.count()

    return JsonResponse({"count": count})


@login_required(login_url="login_fn")
def checkout(request):
    user = request.user
    details = Cart.objects.filter(user=user)

    total = 0
    for i in details:
        total += i.product.price * i.quantity

    tax = total * 2 / 100
    grand_total = total + tax
    details.delete()

    return render(
        request,
        "user/checkout.html",
        {
            "total": total,
            "tax": tax,
            "grand_total": grand_total,
        },
    )


@login_required(login_url="login_fn")
def product_card(request, id):
    details = Products.objects.get(id=id)
    return render(request, "user/product_card.html", {"details": details})


def aboutus(request):
    return render(request, "public/aboutus.html")


@login_required(login_url="login_fn")
def about_us(request):
    return render(request, "user/about_us.html")


def contact(request):
    return render(request, "public/contact.html")
