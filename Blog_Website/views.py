from django.shortcuts import render,redirect
from django.http import HttpResponse,HttpResponseRedirect
from Blog_Website.models import Writer,Content,Category
from Blog_Website.forms import NewPostForm,RegisterForm,NewCategoryForm
from django.contrib.auth import login, authenticate,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages

def home(request):
  context = {
    "authors" : Writer.objects.all(),
    "contents": Content.objects.all(),
    "listofcategories": Category.objects.all()
  }
  return render(request, "home.html", context )
    
    
@login_required
def new_post(request):
  category_list = Category.objects.all()
  contents = Content.objects.all()
  
  if request.method == "POST":
    post = NewPostForm(request.POST)
    if post.is_valid():
      n_post = post.save(commit=False)
      n_post.author = Writer.objects.get(name=request.user)
      n_post.save()
      return redirect("/home")
  else:
    post = NewPostForm()
  
  context = {
    'listofcategories' : category_list,
    'contents' : contents,
    'form' : post
    }  
  
  return render(request,"new_post.html",context)


def new_category(request):
  category_list = Category.objects.all()
  contents = Content.objects.all()
  if request.method == "POST":
    new_category = NewCategoryForm(request.POST)
    if new_category.is_valid():
      added = new_category.cleaned_data.get('categories')
      if added not in categories_list:
        add_category = Content(category = added)
        add_category.save()
        new_category.save()
        return redirect("/home")
  else:
    new_category = NewCategoryForm()
    
  context = {
    'listofcategories' : category_list,
    'contents' : contents,
    'form' : new_category
    }  
  return render(request,"new_category.html",context)


def sign_up(request):
  
  if request.method == "POST":
    form = RegisterForm(request.POST)
    if form.is_valid():
      person_name = form.cleaned_data.get('username')
      new_person = Writer(name=person_name)
      new_person.save()
      form.save()
      return redirect("/home")
  else:
    form = RegisterForm()
  return render(request,"register.html",{'form':form})


def logout_confirm(request):
  if request.method == "POST":
    logout(request)
    messages.success(request, "Logged out successfully.")
    return redirect("home")
  return redirect("home")
  
def full_article(request,id):
  blog_contents = Content.objects.all()
  authors = Writer.objects.all()
  category_list = Category.objects.all()
  post_id = id
  context = {
    'listofcategories' : category_list,
    'contents' : blog_contents,
    'authors' : authors,
    'post' : post_id
  }
  return render(request, "read_full_article.html",context)
  
@login_required
def your_post(request):
  writer = Writer.objects.get(name=request.user)
  contents = Content.objects.filter(author=writer)
  category_list = Category.objects.all()
  
  context = {
    'listofcategories' : category_list,
    'contents' : contents
    }
  
  return render(request, "author_posts.html",context)
  
def category_view(request,id):
  category = Category.objects.get(id = id)
  contents = Content.objects.filter(category=category)
  category_list = Category.objects.all()
  
  context = {
    'listofcategories' : category_list,
    'contents' : contents,
    'category' : category
    }
  
  return render(request, "category_view.html",context)
  
  
def profile_view(request):
  writer = Writer.objects.get(name=request.user)
  contents = Content.objects.all()
  category_list = Category.objects.all()
  
  context = {
    'listofcategories' : category_list,
    'contents' : contents,
    'writer' : writer
    }
  
  return render(request, "profile_view.html",context)
  