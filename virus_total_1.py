import os
import vt

api_key = '0de5e4920a8aa19f8cb1983acbc7bbd39a04e07bfc3cb75555bdda7f0b903345'

url = 'https://otx.alienvault.com/settings' # input('URL:')

with vt.Client(api_key) as client:
    analysis = client.scan_url(url=url,wait_for_completion = True)
    stats = analysis.stats
    for k in stats:
        print(f'{k} : {stats[k]}')