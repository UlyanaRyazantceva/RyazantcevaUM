from django import forms 
from django.core.validators import RegexValidator
from .models import User, Application

login_v = RegexValidator(r'^[a-zA-Z0-9]{6,}$', 'Только латиница и цифры, не менее 6 символов')
password_v = RegexValidator(r'^.{8,}$', 'Не менее 8 символов')

def field(cls, label, placeholder, widget_cls=None, **kw):
    widget_cls = widget_cls or cls.widget 
    return cls(label=label, widget=widget_cls(attrs={'placeholder': placeholder}), **kw)

class RegisterForm(forms.ModelForm):
    login = field(forms.CharField, 'Логин', 'Только латиница и цифры, не менее 6 символов', validators=[login_v])
    password = field(forms.CharField, 'Пароль', 'Не менее 8 символов', widget_cls=forms.PasswordInput, validators=[password_v])
    full_name = field(forms.CharField, 'ФИО', 'Введите ФИО')
    phone = field(forms.CharField, 'Телефон', 'Введите телефон')
    email = field(forms.EmailField, 'Почта', 'Введите почту')
    class Meta:
        model = User
        fields = ['login', 'password', 'full_name', 'phone', 'email']
    def _unique(self, field, msg):
        if User.objects.filter(**{field: self.cleaned_data.get(field)}).exists():
            raise forms.ValidationError(msg)
    def clean_login(self):
        self._unique('login', 'Пользователь с таким логином уже существует')
        return self.cleaned_data['login']

class LoginForm(forms.Form):
    login = field(forms.CharField, 'Логин', 'Только латиница и цифры, не менее 6 символов')
    password = field(forms.CharField, 'Пароль', 'Не менее 8 символов', widget_cls=forms.PasswordInput)

class AppForm(forms.ModelForm):
    room = forms.ChoiceField(label='', choices=Application.Room.choices, widget=forms.Select)
    datetime = forms.DateTimeField(label='', widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}, format='%Y-%m-%dT%h:%M',), input_formats=['%Y-%m-%dT%H:%M'])
    payment = forms.ChoiceField(label='', choices=Application.Payment.choices, widget=forms.Select)
    class Meta:
        model = Application
        fields = ['room', 'datetime', 'payment']