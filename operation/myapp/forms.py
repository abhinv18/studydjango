from django import forms


class AdditionForm(forms.Form):
 num1=forms.IntegerField()
 num2=forms.IntegerField()

