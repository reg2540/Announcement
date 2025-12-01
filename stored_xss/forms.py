from django import forms

class PostForm(forms.Form) :
    title = forms.CharField(max_length=100, label="")
    content = forms.CharField(widget=forms.Textarea, label="")