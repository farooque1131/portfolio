from django import forms
from .models import entryForm, posts, comment
from django.contrib.auth.forms import AuthenticationForm,UsernameField

# form created as class
#creating modelform
class RegisterForm(forms.ModelForm):
    #meta class define the which model will fetch here from models0
    class Meta:
        model = entryForm
        fields = ['name','email','contact_number','password'] # these field will be fetched from entryForm model
        labels = {
               'name': 'your name',
               'email': 'Enter your email',
               'contact_number': 'Phone number',
               'password': 'Password',
        }
        # this widget will make the html element class form-control for css class
        widgets = {
            'name': forms.TextInput(attrs={'class':'form-control'}),
            'email': forms.EmailInput(attrs={'class':'form-control'}),
            'contact_number': forms.TextInput(attrs={'class':'form-control'}),
            'password': forms.TextInput(attrs={'class':'form-control'}),
        }
        # it will appear at the label
        help_texts= {
            'name': 'we only want alphabets',

        }
        # this is django error message for required fields
        error_messages={
            'name':{ 'required':"please fill this"},

        }
class LoginForm(AuthenticationForm):
    username = UsernameField(
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Username'})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'})
    )
 
                

class postCreate(forms.ModelForm):
    class Meta:
        model = posts
        fields = ['title','description','post_image']


        widgets = {
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'style': 'resize: vertical; max-height: 200px;',
                'placeholder': 'Enter the description here...'}),
            'title': forms.TextInput(attrs={'class':'form-control'}),    
        }    


class postComment(forms.ModelForm):
    class Meta:
        model = comment
        exclude = [
            'post',
            'user',
        ]

        widgets={
            'comment': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'style': 'resize: vertical; max-height: 200px;',
                'placeholder': 'Type your comment here'}),
        }