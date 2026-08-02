from django.db import models
from datetime import date

class CatMst(models.Model):
    CategoryId = models.AutoField(primary_key=True)
    CategoryName = models.CharField(max_length=30, unique=True)
    Status = models.BooleanField(default=True)

    def __str__(self):
        return self.CategoryName
    
class SubCatMst(models.Model):
    SubCategoryId = models.AutoField(primary_key=True)
    SubCategoryName = models.CharField(max_length=30, unique=True)
    CategoryId = models.ForeignKey(CatMst,on_delete=models.CASCADE)
    Status = models.BooleanField(default=True)

    def __str__(self):
        return self.SubCategoryName

class StateTbl(models.Model):
    StateId = models.AutoField(primary_key=True)
    StateName = models.CharField(max_length=30, unique=True)
    Status = models.BooleanField(default=True)

    def __str__(self):
        return self.StateName

class CityTbl(models.Model):
    CityId = models.AutoField(primary_key=True)
    CityName = models.CharField(max_length=30, unique=True)
    StateId = models.ForeignKey(StateTbl, on_delete=models.CASCADE)
    Status = models.BooleanField(default=True)

    def __str__(self):
        return self.CityName

class SellerMst(models.Model):
    SellerId = models.AutoField(primary_key=True)
    SellerName = models.CharField(max_length=50)
    CompanyName = models.CharField(max_length=50)
    Description = models.CharField(max_length=100, blank=True)
    Email = models.CharField(max_length=50, unique=True)
    Username = models.CharField(max_length=30, unique=True)
    Password = models.CharField(max_length=30)
    Phone = models.CharField(max_length=15, unique=True)
    Address = models.CharField(max_length=100)
    StateId = models.ForeignKey(StateTbl, on_delete=models.CASCADE)
    CityId = models.ForeignKey(CityTbl, on_delete=models.CASCADE)
    Img = models.ImageField()
    IsActivated = models.BooleanField(default="False")

    def __str__(self):
        return self.SellerName  

class UserMst(models.Model):
    BuyerId = models.AutoField(primary_key=True)
    BuyerName = models.CharField(max_length=50)
    Email = models.CharField(max_length=50, unique=True)
    Username = models.CharField(max_length=30, unique=True)
    Password = models.CharField(max_length=30)
    Phone = models.CharField(max_length=15, unique=True)
    Img = models.ImageField()
    TotalCoin = models.IntegerField(default=10)
    IsActivated = models.CharField(max_length=10,default="False")

    def __str__(self):
        return self.BuyerName

class BankTbl(models.Model):
    BankId = models.AutoField(primary_key=True)
    AccHolderName = models.CharField(max_length=50)
    IFSC = models.CharField(max_length=11)
    AccountNo = models.CharField(max_length=20, unique=True)
    BuyerId = models.ForeignKey(UserMst, on_delete=models.CASCADE)

    def __str__(self):
        return self.AccHolderName


class ItemTbl(models.Model):
    ItemId = models.AutoField(primary_key=True)
    ItemName = models.CharField(max_length=30)
    CategoryId = models.ForeignKey(CatMst, on_delete=models.CASCADE)
    SubCategoryId = models.ForeignKey(SubCatMst, on_delete=models.CASCADE)
    SellerId = models.ForeignKey(SellerMst, on_delete=models.CASCADE)
    Img = models.ImageField()
    Price = models.IntegerField()
    Duration = models.IntegerField()
    StartDate = models.DateField(null=True,blank=True)
    EndDate = models.DateField(null=True,blank=True)
    Status = models.BooleanField(default=False)

    def __str__(self) -> str:
        return self.StartDate.strftime('%d/%m/%y')
    
    def __str__(self) -> str:
        return self.EndDate.strftime('%d/%m/%y')
    
    def __str__(self):
        return self.ItemName

class BiddingTbl(models.Model):
    BidId = models.AutoField(primary_key=True)
    ItemName = models.CharField(max_length=30)
    BuyerName = models.CharField(max_length=30)
    BidCoin = models.IntegerField()
    Date = models.DateField()
    
    def __str__(self) -> str:
        return self.Date.strftime('%d/%m/%y')

    def __str__(self):
        return str(self.BidId)
    

class PaymentTbl(models.Model):
    PaymentId = models.AutoField(primary_key=True)
    TransactionId = models.CharField(max_length=50)
    SellerId = models.ForeignKey(SellerMst, on_delete=models.CASCADE)
    PayDate = models.DateField()

    def __str__(self) -> str:
        return self.PayDate.strftime('%d/%m/%y')

    def __str__(self):
        return self.TransactionId
    
class WinnerTbl(models.Model):
    WinnerId = models.AutoField(primary_key=True)
    ItemName = models.CharField(max_length=30)
    BuyerName = models.CharField(max_length=30)
    BidCoin = models.IntegerField()
    Date = models.DateField()

    def _str_(self) -> str:
        return self.Date.strftime('%d/%m/%y')

    def __str__(self):
        return str(self.WinnerId)
    
class DeliveryTbl(models.Model):
    DeliveryId = models.AutoField(primary_key=True)
    ItemId = models.ForeignKey(ItemTbl, on_delete=models.CASCADE)
    WinnerId = models.ForeignKey(WinnerTbl, on_delete=models.CASCADE)
    Address = models.CharField(max_length=30)
    StateId = models.ForeignKey(StateTbl, on_delete=models.CASCADE)
    CityId = models.ForeignKey(CityTbl, on_delete=models.CASCADE)
    Date = models.DateField()

    def __str__(self) -> str:
        return self.Date.strftime('%d/%m/%y')

    def __str__(self):
        return str(self.DeliveryId)
'''
class CoinTbl(models.Model):
    CoinId = models.AutoField(primary_key=True)
    BuyerId = models.ForeignKey(UserMst, on_delete=models.CASCADE)
    TotalCoin = models.IntegerField(default=10)
    Date = models.DateField(default=date.today())

    def __str__(self):
        return str(self.CoinId)
'''
class CoinTblTrans(models.Model):
    CoinId = models.AutoField(primary_key=True)
    BuyerId = models.CharField(max_length=20)
    TotalCoin = models.IntegerField()
    Date = models.DateField()

    
    def __str__(self):
        return str(self.CoinId)


