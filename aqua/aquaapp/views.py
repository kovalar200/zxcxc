from django.contrib import messages
from django.core import exceptions
from django.db import IntegrityError
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from unicodedata import category

from .models import User, UserType, Gender, Category


def user(request):
    # Проверяем, админ ли пользователь (из сессии)
    is_admin = request.session.get('is_admin', False)

    l1 = User.objects.all()
    sort = request.POST.get('sort')
    category = request.POST.get('findcategory')
    findphone = request.POST.get('findPhone')

    # Добавление (только для админа)
    if is_admin:
        addname = request.POST.get('addname')
        addsirname = request.POST.get('addsirName')
        addphone = request.POST.get('addphone')
        addbirthday = request.POST.get('addbirthday')
        addgender = request.POST.get('addgender')
        addcategory = request.POST.get('addcategory')

        if addname and addsirname and addphone and addbirthday and addgender and addcategory:
            try:
                User.objects.create(
                    name=addname,
                    sirName=addsirname,
                    phoneNumber=addphone,
                    birthday=addbirthday,
                    gender_id=int(addgender),
                    category_id=int(addcategory)
                )
                messages.success(request, 'Пользователь успешно добавлен!')
            except Exception as e:
                messages.error(request, f'Ошибка при добавлении: {str(e)}')

        # Удаление (только для админа)
        del_name = request.POST.get('del')
        if del_name:
            try:
                user_to_delete = User.objects.get(name=del_name)
                user_to_delete.delete()
                messages.success(request, f'Пользователь {del_name} удален!')
            except User.DoesNotExist:
                messages.error(request, f'Пользователь {del_name} не найден!')

        # Редактирование (только для админа)
        edit_id = request.POST.get('edit_id')
        edit_name = request.POST.get('edit_name')
        edit_sirname = request.POST.get('edit_sirName')
        edit_phone = request.POST.get('edit_phone')
        edit_birthday = request.POST.get('edit_birthday')
        edit_gender = request.POST.get('edit_gender')
        edit_category = request.POST.get('edit_category')

        if edit_id and edit_name and edit_sirname and edit_phone and edit_birthday and edit_gender and edit_category:
            try:
                user_to_edit = User.objects.get(id=int(edit_id))
                user_to_edit.name = edit_name
                user_to_edit.sirName = edit_sirname
                user_to_edit.phoneNumber = edit_phone
                user_to_edit.birthday = edit_birthday
                user_to_edit.gender_id = int(edit_gender)
                user_to_edit.category_id = int(edit_category)
                user_to_edit.save()
                messages.success(request, f'Пользователь {edit_name} отредактирован!')
            except User.DoesNotExist:
                messages.error(request, 'Пользователь не найден!')
            except Exception as e:
                messages.error(request, f'Ошибка при редактировании: {str(e)}')

    if findphone:
        l1 = l1.filter(phoneNumber__icontains=findphone)
    if category:
        l1 = l1.filter(category_id=int(category))
    if sort == "asc":
        l1 = l1.order_by('name')
    if sort == "desc":
        l1 = l1.order_by('-name')

    # Получаем списки для выпадающих списков
    genders = Gender.objects.all()
    categories = Category.objects.all()

    return render(request, 'list.html', {
        'people': l1,
        'genders': genders,
        'categories': categories,
        'is_admin': is_admin
    })


def login(request):
    ll = request.POST.get('ll')
    pl = request.POST.get('pl')

    if ll and pl:
        if User.objects.filter(username=ll, password=pl).exists():
            user = User.objects.get(username=ll, password=pl)
            # Сохраняем в сессию
            request.session['user_id'] = user.id
            request.session['is_admin'] = (user.loginType_id == 1)
            return redirect('list')
        else:
            messages.error(request, 'Неверный логин или пароль!')
    return render(request, 'login.html')


def register(request):
    lr = request.POST.get('lr')
    pr1 = request.POST.get('pr1')
    pr2 = request.POST.get('pr2')
    name = request.POST.get('name')
    sirname = request.POST.get('sirName')
    phone = request.POST.get('phone')
    birthday = request.POST.get('birthday')
    category = request.POST.get('category')
    gender = request.POST.get('gender')
    logintype = request.POST.get('logintype')

    if lr and pr1 and pr2:
        if pr1 == pr2:
            if not User.objects.filter(username=lr).exists():
                try:
                    User.objects.create(
                        name=name,
                        sirName=sirname,
                        phoneNumber=phone,
                        birthday=birthday,
                        username=lr,
                        password=pr1,
                        category_id=int(category),
                        gender_id=int(gender),
                        loginType_id=int(logintype)
                    )
                    messages.success(request, 'Регистрация успешна!')
                except IntegrityError as e:
                    messages.error(request, f'Ошибка: {str(e)}')
            else:
                messages.error(request, 'Пользователь с таким логином уже существует!')
    return render(request, 'register.html')