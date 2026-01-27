from django.db import models
from django.utils import timezone

# Create your models here.
class Customer(models.Model):
    name = models.CharField(max_length=100, verbose_name="氏名")
    email = models.EmailField(verbose_name="メールアドレス")
    service = models.CharField(max_length=10,
                             choices=[
                                 ('書店', '書店'),
                                 ('DVD', 'DVD'),
                                 ('図書館', '図書館'),
                                 ], verbose_name="サービス種別")
    business = models.CharField(max_length=10,
                             choices=[
                                 ('取り置き', '取り置き'),
                                 ('貸し出し', '貸し出し'),
                                 ], verbose_name="業務内容")
    store = models.CharField(max_length=10,
                             choices=[
                                 ('浜松', '浜松'),
                                 ('名古屋', '名古屋'),
                                 ('新宿', '新宿'),
                                 ], verbose_name="受け取り店舗")
    trade_date = models.DateField(default=timezone.now, verbose_name="取引日")
    #deadlineのdefaultは、今日から1か月後にしたい
    deadline = models.DateField(default=timezone.now,verbose_name="受け取り期限")
    status = models.CharField(max_length=10,
                              choices=[
                                 ('未受取', '未受取'),
                                 ('受取済', '受取済'),
                                 ('期限切れ', '期限切れ'),
                                 ], 
                                 default='未受取',
                                 verbose_name="ステータス")
    
    def __str__(self):
        return self.name


class MailLog(models.Model):
    sent_date = models.DateTimeField(auto_now_add=True, verbose_name="送信日時")
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, verbose_name="顧客氏名")
    email = models.EmailField(verbose_name="メールアドレス")
    template_name = models.CharField(max_length=20,
                                 choices=[
                                     ('remind', '取り置き期限リマインドメール'),
                                     ('excess', '期限超過メール'),
                                     ('return_remind', '返却期限リマインドメール'),
                                     ('return_excess', '延滞メール'),
                                     ],
                                     verbose_name="テンプレート名")
    #ここの参考文献探して！
    def __str__(self):
        return f"{self.customer.name} - {self.template_name}"
    