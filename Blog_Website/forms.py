from django import forms
from Blog_Website.models import Writer,Content,Category
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class RegisterForm(UserCreationForm):
  email_id = forms.EmailField()
  contact_no = forms.CharField(max_length=50)
  
  class Meta :
    model = User
    fields = ["username","email_id","password1","password2","contact_no"]
  
class NewPostForm(forms.ModelForm):
  class Meta:
    model = Content
    fields = ['category','topic','content','published_date']
    widgets = {
      'published_date' : forms.DateTimeInput(attrs={'type' : 'datetime-local'}),
    }

class NewCategoryForm(forms.ModelForm):
  class Meta:
    model = Category
    fields = "__all__"
