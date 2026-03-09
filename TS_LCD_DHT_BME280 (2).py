import time
import Adafruit_CharLCD as LCD
import sys
import Adafruit_DHT
import http.client
import urllib
import smbus2
import bme280
key = 'AGH7GQHRNH45JP4V'
address = 0x76
bus = smbus2.SMBus(1)
calibration_params = bme280.load_calibration_params(bus, address)
lcd_rs=22
lcd_en=24
lcd_d4=21
lcd_d5=20
lcd_d6=16
lcd_d7=12
lcd_columns=16
lcd_rows=2
lcd_backlight=2
lcd=LCD.Adafruit_CharLCD(lcd_rs,lcd_en,lcd_d4,lcd_d5,lcd_d6,lcd_d7,lcd_columns,lcd_rows,lcd_backlight)
while True:
    data = bme280.sample(bus, address, calibration_params)
    p = data.pressure
    lcd.set_cursor(0,0)
    print("P:{0:0.2f}hPa".format(p))
    lcd.message("P:{0:0.2f}hPa".format(p))
    h,t=Adafruit_DHT.read_retry(22,4)
    lcd.set_cursor(0,1)
    print("T:{0:0.1f}*C,H:{1:0.1f}%".format(t,h))
    lcd.message("T:{0:0.1f}*C,H:{1:0.1f}%".format(t,h))
    time.sleep(5)
    lcd.clear()
    
    params=urllib.parse.urlencode({'field1':t,'field2':h,'field3':p,'key':key})
    headers={'Content-typZZe':'application/x-www-form-urlencoded','accept':'text/plain'}
    conn=http.client.HTTPConnection('api.thingspeak.com:80')
    try:
        conn.request('POST','/update',params,headers)
        response=conn.getresponse()
        data=response.read()
        conn.close()
    except:
        print("Connection Failed")
        break
