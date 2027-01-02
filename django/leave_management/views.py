from django.shortcuts import render
from .forms import LeaveForm

def leave_application(request):

    if request.method == 'POST':
        form = LeaveForm(request.POST)

        if form.is_valid():
            print(form.cleaned_data)

    else:
        form = LeaveForm()

    return render(request, 'leave_management/leave_form.html', {
        'form': form
    })