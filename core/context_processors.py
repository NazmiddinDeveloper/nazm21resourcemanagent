import requests
from datetime import datetime

def prayer_times_processor(request):
    prayer_times = None
    try:
        today = datetime.now().strftime("%Y-%m-%d")
        url = "https://namoz-vaqti.uz/index.php?format=json&region=toshkent-shahri&period=today"
        response = requests.get(url, timeout=3)
        if response.status_code == 200:
            data = response.json()
            t = data['today']['times']
            prayer_times = {
                'tong_saharlik': t.get('bomdod'),
                'quyosh': t.get('quyosh'),
                'peshin': t.get('peshin'),
                'asr': t.get('asr'),
                'shom_iftor': t.get('shom'),
                'xufton': t.get('xufton'),
            }
    except: pass
    return {'prayer_times': prayer_times}