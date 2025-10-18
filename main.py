import pywhatkit as kit

phone = "***"
message = "Auto message test"
hour = 11 # 24 hour format
minute = 50

wait_time = 30

kit.sendwhatmsg(phone,message,hour,minute,wait_time=wait_time,tab_close = true)