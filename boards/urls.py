from django.urls import path

from . import views


urlpatterns = [
    path('', views.board_list, name='board_list'),
    path('create/', views.create_board, name='create_board'),
    path('<int:board_id>/', views.board_detail, name='board_detail'),
    path('<int:board_id>/edit/', views.edit_board, name='edit_board'),
    path('<int:board_id>/delete/', views.delete_board, name='delete_board'),
]
