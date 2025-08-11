# 65114540156-warehouseHw04-05 
การบ้าน Hw04 และ Hw05 ครับ


a. เขียนวิธีการติดตั้งและเปิดใช้งาน clickhouse


ติดตั้ง ubuntu ผ่าน powershell หรือ cmd หลังจากนั้นก็เปิด ubuntu แล้วทำการ พิมพ์ clickhouse-client เพื่อใช้งาน


b. เขียนวิธีนำเข้าข้อมูลจากการบ้านที่ 4. (HW04)


   1.ทำการสร้าง database ก่อน 

	
    CREATE TABLE datasets.ontime

	
    (

	
        Year UInt16,

		
        Quarter UInt8,

		
        Month UInt8,

		
        DayofMonth UInt8,

		
        DayOfWeek UInt8,

		
        FlightDate Date,

		
        AirlineID UInt32,

		
        OriginAirportID UInt32,

		
        DestAirportID UInt32,

		
        Distance UInt32

		
    )

	
    ENGINE = MergeTree()
    ORDER BY (Year, FlightDate);
   2.ทำการนำไฟล์เข้า clickhouse เริ่มจากพิมพ์ cp /mnt/c/Users/YourName/ontime_sample.csv ~/ หลังจากเสร็จแล้วก็พิมพ์

	
   3.clickhouse-client --query="INSERT INTO datasets.ontime FORMAT CSV" < ontime_sample.csv

	
   4. setting django

 
      DATABASES = {

        'default':

            'ENGINE': 'django.db.backends.sqlite3',

            'NAME': BASE_DIR / 'db.sqlite3',

        },

        'clickhouse': {

            'ENGINE': 'clickhouse_backend.backend',

            'NAME': 'datasets',
         
            'USER': 'default',

            'PASSWORD': '',
             
            'HOST': '127.0.0.1',

            'PORT': '9000',

        },
    }
    
		
	5.สร้างตารางโมเดลที่รองรับ clickhouse

 
      from clickhouse_backend import models as ch_models

			
      class Ontime(ch_models.ClickhouseModel):
          Year = ch_models.UInt16Field()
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
              db_table = 'datasets.ontime' 
              managed = False                
              app_label = 'your_app_name'



6.เมื่อรันเว็บจะได้หน้าตาแบบนี้

	
<img width="1411" height="917" alt="สกรีนช็อต 2025-08-10 171012" src="https://github.com/user-attachments/assets/e03c0ac3-1480-4d34-8d06-8e4c81b202e4" />


   c. เขียนวิธีการติดตั้งและเปิดใช้งาน superset

	
    สร้างไฟล์ docker-compose.yml 

	
    เปิด docker desktop 

	
    ทำการรัน docker compose up -d

	
   d. เขียนวิธีการเชื่อม superset กับ clickhouse

	
     ไปที่หน้าเว็บของ superset หลังจากนั้นกด database แล้วกดเครื่องหมาย + แล้วเลือก connect database ตามภาพ

	 
<img width="1919" height="973" alt="image" src="https://github.com/user-attachments/assets/41af733a-d7a7-4dfa-be59-b0a7127be5e0" />

	
    หลังจากนั้นให้เลือก SQlite

	
<img width="493" height="834" alt="image" src="https://github.com/user-attachments/assets/3e50bfda-8e74-4ed8-9f1c-1a77c1a49f57" />

	
    ทำการใส่ลิงค์ database ของ clickhouse 

	
    clickhouse+http://username:password@clickhouse:8123/datasets

	
   e. เขียนวิธีการนำเสนอข้อมูลจากข้อมูล b. บน dashboard ของ superset พร้อมผลลัพธ์


   ผมเชื่อมไม่ได้ครับ มันไม่ฟังพอร์ตเครื่องผมครับ

	
   f. เขียนบทสรุปการใช้งาน
   ถ้าสามารถใช้งาน superset ได้ ก็สามารถสรุปข้อมูลและนำเสนอต่างได้
	
