from django.db import models

from clickhouse_backend import models as ch_models

class Ontime(ch_models.ClickhouseModel):
    Year = ch_models.UInt16Field(primary_key=True)
    Quarter = ch_models.UInt8Field()
    Month = ch_models.UInt8Field()
    DayofMonth = ch_models.UInt8Field()
    DayOfWeek = ch_models.UInt8Field()
    FlightDate = ch_models.DateField()
    AirlineID = ch_models.UInt32Field()
    OriginAirportID = ch_models.UInt32Field()
    DestAirportID = ch_models.UInt32Field()
    Distance = ch_models.UInt32Field()

    class Meta:
        db_table = 'ontime'   # database.table ใน ClickHouse
        managed = False                 # ไม่ให้ Django พยายามสร้าง/แก้ไขตาราง
        app_label = 'myproject'
