from django import forms
from . models import CatMst,SubCatMst,UserMst,SellerMst,StateTbl,CityTbl,BankTbl,ItemTbl,BiddingTbl,PaymentTbl,WinnerTbl,DeliveryTbl,CoinTblTrans
import re

class CatForm(forms.ModelForm):
    class Meta:
        model = CatMst
        fields ='__all__'

class SubCatForm(forms.ModelForm):
    class Meta:
        model = SubCatMst
        fields ='__all__'
    
    def __init__(self, *args, **kwargs):
        super(SubCatForm, self).__init__(*args, **kwargs)
        self.fields['CategoryId'].empty_label='----Select Category----'

class UserForm(forms.ModelForm):
    Password=forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = UserMst
        fields = ('BuyerId','BuyerName','Email','Username','Password','Phone','Img')
        labels= {'BuyerId':'BuyerId','BuyerName':'User Name','Email':'Email','Username':'Username','Password':'Password','Phone':'Phone','Img':'Img'}
      
    def clean_BuyerName(self):
        name = self.cleaned_data.get('BuyerName')
        if not name.isalpha():
            raise forms.ValidationError("Name should contain only letters")
        return name
    def clean_Email(self):
        email = self.cleaned_data.get('Email')
        if not re.match(r'^[a-zA-Z0-9._%+-]+@gmail\.com$', email):
            raise forms.ValidationError("Enter a valid Gmail address")
        return email
    def clean_Username(self):
        username = self.cleaned_data.get('Username')
        if len(username) < 4:
            raise forms.ValidationError("Username must be at least 4 characters")
        return username
    def clean_Password(self):
        password = self.cleaned_data.get('Password')
        if len(password) < 6:
            raise forms.ValidationError("Password must be at least 6 characters")
        return password
    def clean_Phone(self):
        phone = self.cleaned_data.get('Phone')
        if not phone.isdigit() or len(phone) != 10:
            raise forms.ValidationError("Phone must be exactly 10 digits")
        return phone

class SellerForm(forms.ModelForm):
    Password=forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = SellerMst
        fields = ('SellerId','SellerName','CompanyName','Description','Email','Username','Password','Phone','Address','StateId','CityId','Img')
        labels = {'SellerId':'Seller Id','SellerName' : 'Seller Name','CompanyName':'Company Name','Description':'Description','Email':'Email Id','Username': 'Username','Password':'Password','Phone' : 'Phone','Address' :'Address','StateId' : 'StateId','CityId':'CityId','Img':'Img'}
    
    def clean_SellerName(self):
        name = self.cleaned_data.get('SellerName')
        if not name.isalpha():
            raise forms.ValidationError("Name should contain only letters")
        return name
    def clean_Email(self):
        email = self.cleaned_data.get('Email')
        if not re.match(r'^[a-zA-Z0-9._%+-]+@gmail\.com$', email):
            raise forms.ValidationError("Enter a valid Gmail address")
        return email
    def clean_Username(self):
        username = self.cleaned_data.get('Username')
        if len(username) < 4:
            raise forms.ValidationError("Username must be at least 4 characters")
        return username
    def clean_Password(self):
        password = self.cleaned_data.get('Password')
        if len(password) < 6:
            raise forms.ValidationError("Password must be at least 6 characters")
        return password
    def clean_Phone(self):
        phone = self.cleaned_data.get('Phone')
        if not phone.isdigit() or len(phone) != 10:
            raise forms.ValidationError("Phone must be exactly 10 digits")
        return phone
    
    def __init__(self, *args, **kwargs):
        super(SellerForm, self).__init__(*args, **kwargs)
        self.fields['CityId'].empty_label='----Select City----'
        self.fields['StateId'].empty_label='----Select State----'

class SellerFormUpdate(forms.ModelForm):
    class Meta:
        model = SellerMst
        fields = ('SellerId','SellerName','CompanyName','Description','Email','Username','Password','Phone','Address','StateId','CityId','Img','IsActivated')
        labels = {'SellerId':'Seller Id','SellerName' : 'Seller Name','CompanyName':'Company Name','Description':'Description','Email':'Email Id','Username': 'Username','Password':'Password','Phone' : 'Phone','Address' :'Address','StateId' : 'StateId','CityId':'CityId','Img':'Img','IsActivated':'IsActivated'}
     
    def __init__(self, *args, **kwargs):
        super(SellerFormUpdate, self).__init__(*args, **kwargs)
        self.fields['CityId'].empty_label='----Select City----'
        self.fields['StateId'].empty_label='----Select State----'

class StateForm(forms.ModelForm):
    class Meta:
        model = StateTbl
        fields =('StateName',)
        labels ={'StateName':'State Name'}

class CityForm(forms.ModelForm):
    class Meta:
        model = CityTbl
        fields =('CityName','StateId')
        labels={'CityName':'City Name','StateId':'State Name'}
 
    def __init__(self, *args, **kwargs):
        super(CityForm, self).__init__(*args, **kwargs)
        self.fields['StateId'].empty_label='----Select State----'
      
class BankForm(forms.ModelForm):
    class Meta:
        model = BankTbl
        fields ='__all__'
    
    def __init__(self, *args, **kwargs):
        super(BankForm, self).__init__(*args, **kwargs)
        self.fields['BuyerId'].empty_label='----Select Buyer----'
    
class ItemForm(forms.ModelForm):
    class Meta:
        model = ItemTbl
        fields = ('ItemName','CategoryId','SubCategoryId','SellerId','Img','Price','Duration',)
        labels = {'ItemName' : 'Item Name', 'CategoryId' : 'Category Id','SubCategoryId' : 'Sub-Category Id','SellerId':'Seller Id','Img': 'Image' , 'Price' : 'Price', 'Duration':'Duration'}
        
    def __init__(self, *args, **kwargs):
        super(ItemForm, self).__init__(*args, **kwargs)
        self.fields['CategoryId'].empty_label='----Select Category----'
        self.fields['SubCategoryId'].empty_label='----Select SubCategory----'
        self.fields['SellerId'].empty_label='----Select Seller----'

class ItemFormUpdate(forms.ModelForm):
    class Meta:
        model = ItemTbl
        fields = ('ItemName','CategoryId','SubCategoryId','SellerId','Img','Price','Duration','Status','StartDate','EndDate')
        labels = {'ItemName' : 'Item Name', 'CategoryId' : 'Category Id','SubCategoryId' : 'Sub-Category Id','SellerId':'Seller Id','Img': 'Image' , 'Price' : 'Price', 'Duration':'Duration','Status' : 'Status','StartDate': 'start date','EndDate' :'End date'}
        
        widgets = {
    'StartDate': forms.DateInput(attrs={'type': 'date'}),
    'EndDate': forms.DateInput(attrs={'type': 'date'}),
}
    
    def __init__(self, *args, **kwargs):
        super(ItemFormUpdate, self).__init__(*args, **kwargs)
        self.fields['CategoryId'].empty_label='----Select Category----'
        self.fields['SubCategoryId'].empty_label='----Select SubCategory----'
        self.fields['SellerId'].empty_label='----Select Seller----'

class BiddingForm(forms.ModelForm):
    class Meta:
        model = BiddingTbl
        fields ='__all__'
    
        widgets = {
    'Date': forms.DateInput(attrs={'type':'date'}),
}
        
class PaymentForm(forms.ModelForm):
    class Meta:
        model = PaymentTbl
        fields ='__all__'

    widgets = {
    'PayDate': forms.DateInput(attrs={'type': 'date'}),
}

    def __init__(self, *args, **kwargs):
        super(PaymentForm, self).__init__(*args, **kwargs)
        self.fields['SellerId'].empty_label='----Select Seller----'
    
class WinnerForm(forms.ModelForm):
    class Meta:
        model = WinnerTbl
        fields ='__all__'

        widgets = {
    'WinDate': forms.DateInput(attrs={'type':'date'}),
}

    def __init__(self, *args, **kwargs):
        super(WinnerForm, self).__init__(*args, **kwargs)
        self.fields['ItemName'].empty_label='----Select Item----'
        self.fields['BuyerName'].empty_label='----Select Buyer----'


class DeliveryForm(forms.ModelForm):
    class Meta:
        model = DeliveryTbl
        fields ='__all__'

        widgets = {
    'Date': forms.DateInput(attrs={'type': 'date'}),
    
}

    def __init__(self, *args, **kwargs):
        super(DeliveryForm, self).__init__(*args, **kwargs)
        self.fields['ItemId'].empty_label='----Select Item----'
        self.fields['WinnerId'].empty_label='----Select Winner----'
        self.fields['StateId'].empty_label='----Select State----'
        self.fields['CityId'].empty_label='----Select City----'
    
'''  
class CoinForm(forms.ModelForm):
    class Meta:
        model = CoinTbl
        fields =('BuyerId',)
        labels ={'BuyerId' : 'BuyerId'}

    def __init__(self, *args, **kwargs):
        super(CoinForm, self).__init__(*args, **kwargs)
        self.fields['BuyerId'].empty_label='----Select Buyer----'
'''  

class CoinTransForm(forms.ModelForm):
    class Meta:
        model = CoinTblTrans
        fields=('TotalCoin',)
        labels={'TotalCoin':'TotalCoin'} 

        widgets = {
    'Date': forms.DateInput(attrs={'type': 'date'}),
    
}
         

      
       































































































































       