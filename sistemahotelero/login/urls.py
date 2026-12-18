from django.urls import path,reverse_lazy
from login.views import *
from django.contrib.auth import views as auth_views

urlpatterns = [
   path("", login_view, name="login"),
   path("logout/",cerrar_sesion,name="logout"),
   path(
    "password_reset/",
    CustomPasswordResetView.as_view(
        template_name="login/forgot_password.html",
        email_template_name="login/reset_email.txt",
        html_email_template_name="login/estilo_reset.html",
        subject_template_name="login/reset_subject.txt",
        success_url=reverse_lazy("password_reset_done"),
    ),
    name="password_reset",
),
   path(
        "password_reset/done/",
        auth_views.PasswordResetDoneView.as_view(
            template_name="login/reset_done.html"
        ),
        name="password_reset_done",
    ),
   path(
        "reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="login/reset_confirm.html",
            success_url=reverse_lazy("password_reset_complete"),
        ),
        name="password_reset_confirm",
    ),
   path(
        "reset/done/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="login/reset_complete.html"
        ),
        name="password_reset_complete",
    ),
]

