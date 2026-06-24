from django.shortcuts import render

# Paginas Privadas
#@login_required(login_url='u_usr_login')
def v_inicio(request):
	return render(request,'inicio.html', {})