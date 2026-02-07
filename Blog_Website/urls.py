# App urls 

from django.urls import path
from Blog_Website import views 

urlpatterns = [
  path('home/',views.home,name='home'),
  path('Signup/',views.sign_up,name='sign_up'),
  path('logout/', views.logout_confirm, name='logout'),
  path('Account_info/',views.profile_view,name='profile_view'),
  path('new_post/',views.new_post,name='new_post'),
  path('add_category/',views.new_category,name='new_category'),
  path('Read_document/<int:id>',views.full_article,name='full_article'),
  path('Your_Posts/',views.your_post,name='your_post'),
  path('PostsByCategory/<int:id>',views.category_view,name='category_view'),
  ]