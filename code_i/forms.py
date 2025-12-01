from django import forms

class PingForm(forms.Form) :
    addr = forms.CharField()