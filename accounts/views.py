from django.views import View
from django.http import HttpResponse

class DashboardView(View):
    def get(self, request):
        return HttpResponse("Accounts App → Dashboard View Working!")