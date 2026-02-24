from django.views import View
from django.http import HttpResponse
from django.shortcuts import render, redirect
class LoginView(View):
    def get(self, request):
        return render(request, 'theme.html')

class DashboardView(View):
    def get(self, request):
        # Har baar manually check karna padega
        if not request.user.is_authenticated:
            return redirect('/')  
        
        return render(request, 'pages/dashboard.html')