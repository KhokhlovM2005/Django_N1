from django.http import HttpResponse
from django.shortcuts import render, reverse
from datetime import datetime
import os
def home_view(request):
    template_name = 'app/home.html'
    # впишите правильные адреса страниц, используя
    # функцию `reverse`
    pages = {
        'Главная страница': reverse('home'),
        'Показать текущее время': reverse('time'),
        'Показать содержимое рабочей директории': reverse('workdir')
    }
    
    # context и параметры render менять не нужно
    # подбробнее о них мы поговорим на следующих лекциях
    context = {
        'pages': pages
    }
    return render(request, template_name, context)


def time_view(request):
    # Получаем текущее время
    current_time = datetime.now()

    # Форматируем время в удобочитаемый вид
    # Можно настроить формат по желанию
    formatted_time = current_time.strftime("%H:%M:%S %d.%m.%Y")

    msg = f'Текущее время: {formatted_time}'
    return HttpResponse(msg)


def workdir_view(request):
    # Получаем текущую рабочую директорию
    current_directory = os.getcwd()

    # Получаем список файлов и папок в рабочей директории
    files_and_folders = os.listdir(current_directory)

    # Форматируем вывод через запятую
    file_list = ", ".join(files_and_folders)
    msg = f'Содержимое рабочей директории: {file_list}'

    return HttpResponse(msg)
