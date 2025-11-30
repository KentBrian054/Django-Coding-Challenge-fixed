from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.utils.translation import gettext as _

from accounts_app.forms import EditUserForm, InviteUserForm
from accounts_app.models import UserInvitation


class ProfileView(LoginRequiredMixin, View):
    def get(self, request, *args, **kwargs):
        return render(request, "accounts_app/profile.html", {
            "form": EditUserForm(instance=request.user), 
            "invite_user_form": InviteUserForm()
        })
    
    def post(self, request, *args, **kwargs):
        # Check if this is an invite user form submission
        if 'invite_form' in request.POST:
            # This is an invite user form submission
            invite_user_form = InviteUserForm(request.POST)
            
            if invite_user_form.is_valid():
                # Check if an invitation for this email already exists and is not expired
                UserInvitation.objects.filter(email=invite_user_form.cleaned_data["email"]).delete()

                invitation = UserInvitation(email=invite_user_form.cleaned_data["email"], invited_by=request.user)
                invitation.save()

                invitation.send_invitation_email()
                
                messages.success(request, _("Invitation sent successfully!"))
                return redirect("home")
            else:
                return render(request, "accounts_app/profile.html", {
                    "form": EditUserForm(instance=request.user),
                    "invite_user_form": invite_user_form
                })
        else:
            # This is a profile update form submission
            form = EditUserForm(request.POST, instance=request.user)
            
            if form.is_valid():
                form.save()
                messages.success(request, _("Profile updated successfully!"))
                return redirect("home")
            else:
                messages.error(request, _("Please correct the errors below."))
                return render(request, "accounts_app/profile.html", {
                    "form": form, 
                    "invite_user_form": InviteUserForm()
                })