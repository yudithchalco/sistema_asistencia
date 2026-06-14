import schedule
import time

schedule.every().day.at("09:00").do(enviar_reporte_entrada)

schedule.every().day.at("20:00").do(enviar_reporte_salida)

while True:
    schedule.run_pending()
    time.sleep(60)