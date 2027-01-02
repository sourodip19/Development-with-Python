from django import forms

class LeaveForm(forms.Form):

    name = forms.CharField(max_length=100)

    email = forms.EmailField()

    leave_type = forms.ChoiceField(
        choices=[
            ('vacation', 'Vacation Leave'),
            ('sick', 'Sick Leave')
        ]
    )

    to_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'})
    )

    end_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'})
    )