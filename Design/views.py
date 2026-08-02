from django.shortcuts import render,redirect
from django import forms
from django.db.models import Q,F
from django.utils import timezone
from . models import CatMst,UserMst,SubCatMst,SellerMst,StateTbl,CityTbl,BankTbl,ItemTbl,BiddingTbl,PaymentTbl,WinnerTbl,DeliveryTbl,CoinTblTrans
from . forms import CatForm,SubCatForm,UserForm,SellerForm,StateForm,CityForm,BankForm,ItemForm,BiddingForm,PaymentForm,WinnerForm,DeliveryForm,ItemFormUpdate,SellerFormUpdate,CoinTransForm
from datetime import date
from django.template import loader
from django.http import HttpResponse
from django.http import HttpResponseRedirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate
from django.db.models import Count, Min

def IndexView(request):
    return render(request, 'index.html')

def ContactUs(request):
    return render(request, 'contact.html')

def About(request):
    return render(request, 'About.html')

def CatTrans(request):
    form=CatForm(request.POST)
    if(form.is_valid()):
        form.save()
    return render(request,'Admin/CatForm.html',{'form':form})


def SubCatTrans(request):
    form=SubCatForm(request.POST)
    if(form.is_valid()):
        form.save()
    return render(request,'Admin/SubCatForm.html',{'form':form})

def UserTrans(request,id=0):
    if request.method=="GET": 
        if (id==0):
            form = UserForm()
        else:
            Uid = UserMst.objects.get(pk=id)
            form = UserForm(instance=Uid)
        return render(request,"UserForm.html", {'form': form}) 
    else:
         
        if (id==0):
            form= UserForm(request.POST, request.FILES)
            
        else:
            Uid = UserMst.objects.get(pk=id)
            form = UserForm(request.POST, request.FILES, instance=Uid)
        if form.is_valid():
            form.save()
            return redirect('UserTrans')
        else:
            print(form.errors)
            return render(request, "UserForm.html", {'form': form})

def UserList(request):
    UserSession = request.session.get('User')
    context={'UserList': UserMst.objects.filter(Username=UserSession)}
    return render(request,'Client/UserList.html',context)

def SellerTrans(request,id=0):
    if request.method=="GET":
        if (id==0):
            form = SellerForm()
        else:
            Sid = SellerMst.objects.get(pk=id)
            form = SellerForm(instance=Sid)
        return render(request,"SellerForm.html", {'form': form}) 
    else:
        if (id==0):
            form= SellerForm(request.POST, request.FILES)
        else:
            Sid = SellerMst.objects.get(pk=id)
            form = SellerForm(request.POST, request.FILES, instance=Sid)
        if form.is_valid():
            form.save()
            return redirect('SellerTrans')
        else:
            print(form.errors)
            return render(request, "SellerForm.html", {'form': form})
    
def SellerList(request):
    SellerSession = request.session.get('Seller')
    context={'SellerList': SellerMst.objects.filter(Username=SellerSession)}
    return render(request,'Seller/SellerList.html',context)

def SellerApproveList(request):
    context={'SellerList': SellerMst.objects.filter(IsActivated=False)}
    return render(request,'Admin/SellerApproveList.html',context)

def fpw(request):
    return render(request,'fpw.html')

def forgotpassword(request):
    if request.method == "POST":
        Username = request.POST.get('Username')
        Email = request.POST.get('Emailid')
        UserType = request.POST.get('User')   # Admin/User/Seller

        if UserType == "User":
            if UserMst.objects.filter(Username=Username, Email=Email).exists():
                member = UserMst.objects.get(Username=Username, Email=Email)
                msg = "Your Password is: " + member.Password
            else:
                msg = "Invalid Username or Email"

        elif UserType == "Seller":
            if SellerMst.objects.filter(Username=Username, Email=Email).exists():
                member = SellerMst.objects.get(Username=Username, Email=Email)
                msg = "Your Password is: " + member.Password
            else:
                msg = "Invalid Username or Email"

        else:
            msg = "Invalid User Type"

        return render(request, 'fpw.html', {'msg': msg})

    return render(request, 'fpw.html')

#def cpw(request):
#    return render(request,'cpw.html')

def clientchangepassword(request):
    if(request.method=="POST"):
        Username = request.session.get('User')
        Opw=request.POST['oldpassword']
        Npw=request.POST['newpassword']
        Cpw=request.POST['cnfpassword']
        if(Npw==Cpw):
            if(UserMst.objects.filter(Q(Username=Username)& Q(Password=Opw)).exists()):
                member = UserMst.objects.get(Username=Username)
                member.Password =Npw
                member.save()
                msg="Update successfully"
                context={"msg": msg}
                return render(request,'Client/cpw.html',context)
            else:
                msg="invalid information"
                context={"msg":msg}
                return render(request,'Client/cpw.html',context)
        else:
            msg="New and ConfirmPassword not matched"
            context={"msg":msg}
            return render(request,'Client/cpw.html',context)
    else:
        return render(request,'Client/cpw.html')
    return render(request,'Client/cpw.html')

def login(request):
    flag=0
    if(request.method=='POST' and flag==0):
        Uname=request.POST['Username']
        Pword=request.POST['Password']
        UserType= request.POST['User']
        if(Uname=='Admin' and Pword=='Admin' and UserType=='Admin'):
            request.session['Admin'] = Uname
            flag=1
            return redirect('Admindashboard')
        elif(flag==0 and UserType=='User' and (UserMst.objects.filter(Q(Username=Uname) & Q(Password=Pword)).exists())):
            user = UserMst.objects.get(Username=Uname, Password=Pword)
            request.session['User']=Uname
            request.session['Name'] = user.BuyerName
            request.session['TotalCoin'] = user.TotalCoin
            flag=1
            return redirect('Clientdashboard')
        elif(flag==0 and UserType=='Seller' and (SellerMst.objects.filter(Q(Username=Uname) & Q(Password=Pword) & Q(IsActivated=True)).exists())):
            seller = SellerMst.objects.get(Username=Uname, Password=Pword)
            request.session['Seller']=Uname
            request.session['Name'] = seller.SellerName
            flag=1
            return redirect('Sellerdashboard')
        else:
            form=AuthenticationForm()
            return render(request,'Login.html',{'form':form})
    else:
        form=AuthenticationForm()
        return render(request,'Login.html',{'form': form})

def Admindashboard(request):
    return render(request, "Admin/index.html")

def Clientdashboard(request):
    return render(request, "Client/index.html")

def Sellerdashboard(request):
    return render(request, "Seller/index.html")

def logout(request):
    if 'Admin' in request.session:
        del request.session['Admin']
        return redirect("login")
    if 'User' in request.session:
        del request.session['User']
        return redirect("login")
    if 'Seller' in request.session:
        del request.session["Seller"]
        return redirect("login")
    

def sellerchangepassword(request):
    if(request.method=="POST"):
        Username = request.session.get('Seller')
        Opw=request.POST['oldpassword']
        Npw=request.POST['newpassword']
        Cpw=request.POST['cnfpassword']
        if(Npw==Cpw):
            if(SellerMst.objects.filter(Q(Username=Username)& Q(Password=Opw)).exists()):
                member = SellerMst.objects.get(Username=Username)
                member.Password=Npw
                member.save()
                msg="Update successfully"
                context={"msg": msg}
                return render(request,'Seller/cpw.html',context)
            else:
                msg="invalid information"
                context={"msg":msg}
                return render(request,'Seller/cpw.html',context)
        else:
            msg="New and ConfirmPassword not matched"
            context={"msg":msg}
            return render(request,'Seller/cpw.html',context)
    else:
        return render(request,'Seller/cpw.html')
    
    return render(request,'Seller/cpw.html')

def StateTrans(request, id=0):
    if request.method=="GET": 
        if (id==0):
            form = StateForm()
        else:
            sid = StateTbl.objects.get(pk=id)
            form = StateForm(instance=sid)
        return render(request,"Admin/StateForm.html", {'form': form}) 
    else:
        if (id==0):
            form= StateForm(request.POST)
        else:
            sid = StateTbl.objects.get(pk=id)
            form = StateForm(request.POST, instance=sid)
        if form.is_valid():
            form.save()
        return redirect('StateTrans')
    
def StateList(request):
    context={'StateList': StateTbl.objects.filter(Status=True)}
    return render(request,'Admin/StateList.html',context)

def StateDelete(request, id):
    state = StateTbl.objects.get(pk=id)
    state.Status = False   
    state.save()
    return redirect('StateList')

def CityTrans(request, id=0):
    if request.method=="GET": 
        if (id==0):
            form = CityForm()
        else:
            cid = CityTbl.objects.get(pk=id)
            form = CityForm(instance=cid)
        return render(request,"Admin/CityForm.html", {'form': form}) 
    else:
        if (id==0):
            form= CityForm(request.POST)
        else:
            cid = CityTbl.objects.get(pk=id)
            form = CityForm(request.POST, instance=cid)
        if form.is_valid():
            form.save()
        return redirect('CityTrans')
    
def CityList(request):
    context={'CityList': CityTbl.objects.all()}
    return render(request,'Admin/CityList.html',context)

def CityDelete(request, id):
    state = CityTbl.objects.get(pk=id)
    state.Status = False   
    state.save()
    return redirect('CityList')

def BankTrans(request):
    form=BankForm(request.POST)
    if(form.is_valid()):
        form.save()
    return render(request,'Admin/BankForm.html',{'form':form})

'''
def WinnerTranss(request):
    if(request.method=="POST"):
        ItemName = request.POST.get('ItemId')
        BuyerName = request.POST.get('User')
        Date = request.POST.get('TDate')
        Coin = request.POST.get('Coin')
        WinnerTbl.objects.create(ItemName=ItemName, BuyerName=BuyerName, BidCoin=Coin, Date=Date)

    return render(request,'Admin/WinnerForm.html')

def WinnerTrans(request):
    ItemName  = request.GET.get('id', '') 
    today =  date.today() 
    unique_bids = BiddingTbl.objects.filter(ItemName=ItemName).values('BidCoin').annotate(count=Count('*')).filter(count=1)
    if unique_bids.exists():
        min_bid = unique_bids.aggregate(min_bid=Min('BidCoin'))['min_bid']
        winner = BiddingTbl.objects.filter(ItemName=ItemName, BidCoin=min_bid).first()
        if winner:
            BidCoin = winner.BidCoin
            BuyerName = winner.BuyerName

     
    context = {
        'ItemName': ItemName,'BuyerName':BuyerName,'BidCoin':BidCoin,'Date':today 
    }

    form = WinnerForm(initial={'ItemName':ItemName, 'BuyerName':BuyerName, 'BidCoin':BidCoin, 'TDate':today})
    context['form'] = form
    if(request.POST):
        form = WinnerForm(request.POST)
        if(form.is_valid()):
            form.save()
    return render(request, 'Admin/WinnerForm.html', context)
'''
def WinnerView(request):
    ItemName = request.GET.get('id', '')
    today = date.today()

    winner = None

    unique_bids = (
        BiddingTbl.objects
        .filter(ItemName=ItemName)
        .values('BidCoin')
        .annotate(count=Count('BidCoin'))
        .filter(count=1)
    )

    if unique_bids.exists():
        min_bid = unique_bids.aggregate(min_bid=Min('BidCoin'))['min_bid']

        winner = BiddingTbl.objects.filter(
            ItemName=ItemName,
            BidCoin=min_bid
        ).first()

    context = {
        'ItemName': ItemName,
        'winner': winner,
        'Date': today
    }

    return render(request, 'Admin/WinnerDisplay.html', context)

def DeliveryTrans(request):
    form=DeliveryForm(request.POST)
    if(form.is_valid()):
        form.save()
    return render(request,'Admin/DeliveryForm.html',{'form':form})

def set_seller_in_form(request, form):
    seller_username = request.session.get('Seller')
    if not seller_username:
        return None
    seller = SellerMst.objects.filter(Username=seller_username).first()
    if not seller:
        return None
    form.fields['SellerId'].queryset = SellerMst.objects.filter(pk=seller.pk)
    form.fields['SellerId'].initial = seller.pk
    return seller

def ItemTrans(request, id=0):
    if request.method=="GET": 
        if (id==0):
            form = ItemForm()
        else:
            Iid = ItemTbl.objects.get(pk=id)
            form = ItemForm(instance=Iid)
        set_seller_in_form(request, form)
        return render(request,"Seller/ItemForm.html", {'form': form}) 
    else:
        if (id==0):
            form= ItemForm(request.POST, request.FILES)
        else:
            Iid = ItemTbl.objects.get(pk=id)
            form = ItemForm(request.POST, request.FILES, instance=Iid)

        seller = set_seller_in_form(request, form)
        if form.is_valid():
            item = form.save(commit=False)
            if seller is not None:
                item.SellerId = seller
            item.save()
            return redirect('ItemList')

        return render(request,"Seller/ItemForm.html", {'form': form})
    
def ItemList(request):
    SellerSession = request.session.get('Seller')
    context = {'ItemList': ItemTbl.objects.filter(SellerId__Username=SellerSession)}
    return render(request,'Seller/ItemList.html',context)

def ItemApproveList(request):
    context={'ItemList': ItemTbl.objects.filter(Status=False)}
    return render(request,'Admin/ItemApproveList.html',context)

def ApprovedItemList(request):
    context={'ItemList': ItemTbl.objects.filter(Status=True)}
    return render(request,'Admin/ApprovedItemList.html',context)

def ItemDelete(request, id):
    Item = ItemTbl.objects.get(pk=id)
    Item.Status = False
    Item.save()
    return redirect('ApprovedItemList')

def BiddingTranss(request):
    if(request.method=="POST"):
        itemid = request.POST.get('ItemId')
        buyername = request.session.get('User')
        bdate = request.POST.get('TDate')
        coin = request.POST.get('Coin')
        pendingcoin= request.POST.get("PendingCoin")
        if(int(coin)-int(pendingcoin) <0):

            BiddingTbl.objects.create(ItemName=itemid, BuyerName=buyername, Date=bdate, BidCoin=coin)
 
            if(UserMst.objects.filter(Q(Username=buyername)).exists()):
                
                member = UserMst.objects.get(Username=buyername)
                pendingcoin=member.TotalCoin
                member.TotalCoin = member.TotalCoin - int(coin) 
                member.save()
        else:
            msg="Insufficient Coin"
            context={"msg": msg}
            return render(request,'Client/BiddingForm.html',context)


    return redirect(ClientViewList)  




def BiddingTrans(request):
    ItemId  = request.GET.get('id', '') 
    today =  date.today() 
    buyername = request.session.get('User')
    if(UserMst.objects.filter(Q(Username=buyername)).exists()):
                
        member = UserMst.objects.get(Username=buyername)
        pendingcoin=member.TotalCoin
    context = {
        'ItemId': ItemId,'TDate':today,'PendingCoin':pendingcoin
    }

    form = BiddingForm(initial={'ItemId':ItemId, 'TDate':today})
    context['form'] = form
    if(request.POST):
        form = BiddingForm(request.POST)
        if(form.is_valid()):
            form.save()
    return render(request, 'Client/BiddingForm.html', context)

def PaymentTrans(request):
    form=PaymentForm(request.POST)
    if(form.is_valid()):
        form.save()
    return render(request,'Client/PaymentForm.html',{'form':form})

def ItemTransUpdate(request, id=0):
    if request.method=="GET": 
        if (id==0):
            form = ItemFormUpdate()
        else:
            Iid = ItemTbl.objects.get(pk=id)
            form = ItemFormUpdate(instance=Iid)
        return render(request,"Admin/ItemForm.html", {'form': form}) 
    else:
        if (id==0):
            form = ItemFormUpdate(request.POST, request.FILES)
        else:
            Iid = ItemTbl.objects.get(pk=id)
            form = ItemFormUpdate(request.POST, request.FILES, instance=Iid)
        if form.is_valid():
            form.save()
            return redirect('ItemApproveList')

        return render(request,"Admin/ItemForm.html", {'form': form})
 
def SellerTransUpdate(request,id=0):
    if request.method=="GET":
        if (id==0):
            form = SellerFormUpdate()
        else:
            Sid = SellerMst.objects.get(pk=id)
            form = SellerFormUpdate(instance=Sid)
        return render(request,"Admin/SellerForm.html", {'form': form}) 
    else:
        if (id==0):
            form= SellerFormUpdate(request.POST, request.FILES)
        else:
            Sid = SellerMst.objects.get(pk=id)
            form = SellerFormUpdate(request.POST, request.FILES, instance=Sid)
        if form.is_valid():
            form.save()
        return redirect('SellerApproveList')    

def OutsideViewList(request):
    context = {'ItemList': ItemTbl.objects.filter(Status=True)}
    return render(request,'ViewList.html',context)
 
def ClientViewList(request):
    context = {'ItemList': ItemTbl.objects.filter(Status=True)}
    return render(request,'Client/ViewList.html',context)

def AdminViewList(request):
    context = {
        'ItemList': ItemTbl.objects.filter(Status=True, EndDate__lte=date.today())
        .exclude(ItemName__in=WinnerTbl.objects.values_list('ItemName', flat=True))
    }
    return render(request,'Admin/ViewList.html',context)

def AddCoins(request):
    if request.method == "POST":
        form = CoinTransForm(request.POST)
        if form.is_valid():
            coin = form.save(commit=False)
            coin.BuyerId = request.session.get('User')  
            coin.Date  =  date.today()
            coin.save()
            if(UserMst.objects.filter(Q(Username=coin.BuyerId)).exists()):
                member = UserMst.objects.get(Username=coin.BuyerId)
                member.TotalCoin = member.TotalCoin + coin.TotalCoin
                member.save()
            return redirect('AddCoins')
    else:
        form = CoinTransForm()

    return render(request, 'Client/AddCoin.html', {'form': form})


