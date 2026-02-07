from django.http import HttpResponse , HttpRequest

def hikoyalar(request: HttpRequest):
    return HttpResponse("<a href='https://tafakkur.net/hikoyalar' target='_blank'>Hikoyalar</a>")

def chess(request: HttpRequest):
    return HttpResponse("<a href='https://www.chess.com/' target='_blank'>Chess</a>")

def youtube(request: HttpRequest):
    return HttpResponse("<a href='https://www.youtube.com/' target='_blank'>Youtube</a>")