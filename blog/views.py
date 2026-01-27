from django.shortcuts import render, redirect
from django.views import View
from .models import Customer, MailLog
from django.core.paginator import Paginator
from .filters import CustomerFilter





# Create your views here.
def top(request):
    context = {'top': 'top'}
    return render(request, 'blog/top.html', context)
    

#顧客情報の閲覧
class CustomerList(View):
    def get(self,request):
        Customers = Customer.objects.all()
        
        Customer_filter = CustomerFilter(request.GET,queryset=Customers)#フィルタ適用
        filtered_Customers = Customer_filter.qs
        
        
        paginator = Paginator(filtered_Customers,10) #1ページに10件
        page = request.GET.get('page')
        paginated_Customers = paginator.get_page(page)
        
        
        context = {
            'Customer_filter':Customer_filter,
            'Customers':paginated_Customers,#フィルタ後のデータのみを渡す
        }
        return render(request,'blog/customer_list.html',context)

customer_list = CustomerList.as_view()

def mail_select(request):
    context = {'mail_select': 'mail_select'}
    #参考文献！！！！！！！！
    if request.method == 'POST':
        request.session['customer_ids'] = request.POST.getlist('customer_ids')
    return render(request, 'blog/mail_select.html', context)

def remind_mail(request):
    #参考文献！！！！！！！！
    if request.method == 'POST':
        customer_ids = request.session.get('customer_ids', [])
        customers = Customer.objects.filter(id__in=customer_ids)

        for c in customers:
            MailLog.objects.create(
                customer=c,
                email=c.email,
                template_name='取り置き期限リマインド'
            )

        return redirect('complete')
    context = {'remind_mail': remind_mail}
    return render(request, "blog/remind_mail.html", context)

def excess_mail(request):
        #参考文献！！！！！！！！
    if request.method == 'POST':
        customer_ids = request.session.get('customer_ids', [])
        customers = Customer.objects.filter(id__in=customer_ids)

        for c in customers:
            MailLog.objects.create(
                customer=c,
                email=c.email,
                template_name='期限超過メール'
            )

        return redirect('complete')
    context = {'excess_mail': excess_mail}
    return render(request, "blog/excess_mail.html", context)

def return_remind_mail(request):
        #参考文献！！！！！！！！
    if request.method == 'POST':
        customer_ids = request.session.get('customer_ids', [])
        customers = Customer.objects.filter(id__in=customer_ids)

        for c in customers:
            MailLog.objects.create(
                customer=c,
                email=c.email,
                template_name='返却期限リマインドメール'
            )

        return redirect('complete')
    context = {'return_remind_mail': return_remind_mail}
    return render(request, "blog/return_remind_mail.html", context)

def return_excess_mail(request):
        #参考文献！！！！！！！！
    if request.method == 'POST':
        customer_ids = request.session.get('customer_ids', [])
        customers = Customer.objects.filter(id__in=customer_ids)

        for c in customers:
            MailLog.objects.create(
                customer=c,
                email=c.email,
                template_name='延滞メール'
            )

        return redirect('complete')
    context = {'return_excess_mail': return_excess_mail}
    return render(request, "blog/return_excess_mail.html", context)

def complete(request):
    context = {'complete': complete}
    return render(request, "blog/complete.html", context)

def mail_log(request):
    #参考文献！！！！！！！！
    logs = MailLog.objects.select_related('customer').order_by('-sent_at')
    context = {'logs': logs}
    return render(request, "blog/mail_log.html", context)
