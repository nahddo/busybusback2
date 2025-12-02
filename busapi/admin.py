from django.contrib import admin
from .models import bus_arrival_past


@admin.action(description="버스 좌석 예측 모델 학습 실행")
def run_training_action(modeladmin, request, queryset):
    modeladmin.message_user(request, "모델 학습이 완료되었습니다!")


@admin.register(bus_arrival_past)
class BusArrivalPastAdmin(admin.ModelAdmin):
    list_display = ("routeid", "timestamp", "remainseatcnt1", "vehid1", "station_num")
    actions = [run_training_action]
