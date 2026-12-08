from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin_login/", views.admin_login, name="admin_login"),
    
    path("submit_enquiry/", views.submit_enquiry, name="submit_enquiry"),
    path("list_contacts/", views.list_contacts, name="list_contacts"),

    path("add_kata/", views.add_kata, name="add_kata"),
    path("list_katas/", views.list_katas, name="list_katas"),
    path("update_kata/<int:pk>/", views.update_kata, name="update_kata"),
    path("delete_kata/<int:pk>/", views.delete_kata, name="delete_kata"),

    path("add_gallery/", views.add_gallery, name="add_gallery"),
    path("list_galleries/", views.list_galleries, name="list_galleries"),
    path("update_gallery/<int:pk>/", views.update_gallery, name="update_gallery"),
    path("delete_gallery/<int:pk>/", views.delete_gallery, name="delete_gallery"),

    path("add_member/", views.add_member, name="add_member"),
    path("list_members/", views.list_members, name="list_members"),
    path("update_member/<int:pk>/", views.update_member, name="update_member"),
    path("delete_member/<int:pk>/", views.delete_member, name="delete_member"),

    path("add_content/", views.add_content, name="add_content"),
    path("list_contents/", views.list_contents, name="list_contents"),
    path("update_content/<int:pk>/", views.update_content, name="update_content"),
    path("delete_content/<int:pk>/", views.delete_content, name="delete_content"),

    path("add_affiliation/", views.add_affiliation, name="add_affiliation"),
    path("list_affiliations/", views.list_affiliations, name="list_affiliations"),
    path("update_affiliation/<int:pk>/", views.update_affiliation, name="update_affiliation"),
    path("delete_affiliation/<int:pk>/", views.delete_affiliation, name="delete_affiliation"),

]
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)