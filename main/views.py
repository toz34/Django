from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def index(request):

    context = {'title':'HOME - Главная', 'content':'Магазин мебели HOME'}
    return render(request, 'main/index.html', context)

def about(request):
    context = {'title':'HOME - О нас ', 'content':'О нас', 'text_on_page':'Это лучший магазин. У нас самый качественнй и лучший товар в городе.'}
    return render(request, 'main/about.html', context) 

def delivery(request):
    context = {'title':'HOME - Доставка и оплата', 'content':'Доставка и оплата', 'text_on_page':'Товар Вы можете забрать непосредственно у нас в магазине. Также возможна доставка любой службой доставки - по договоренности.'}
    return render(request, 'main/delivery.html', context)

def contacts(request):
    context = {'title':'HOME - Контакты ', 'content':'Контактная информация', 'text_on_page':'Связаться с нами Вы можете по номеру: +38-095-78-99-380. Также на этот номер подключен Viber и Telegram.'}
    return render(request, 'main/contacts.html', context)