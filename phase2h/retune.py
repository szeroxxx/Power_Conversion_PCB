from pathlib import Path
import json
s=Path('../snapshots/023-2G-pre-compensation/gen.py').read_text(encoding='utf8')
s=s.replace("'1.3k' if motor else '2.21k'","'560' if motor else '1.3k'").replace("C(47,145,'100n')","C(47,145,'1uC')").replace("min(n,6),'10u'","min(n,6),'22u'").replace("n-6,'10u'","n-6,'22u'")
s=s.replace("caps.update({'1uT'","caps.update({'22u':('GRM32ER71E226KE15L','1210_3225Metric'),'1uC':('GRM188R71C105KA12D','0603_1608Metric'),'1uT'").replace("{'1uT':'1u 50V'","{'1uC':'1u','1uT':'1u 50V'")
Path('gen.py').write_text(s,encoding='utf8')
a=json.load(open('prices.json',encoding='utf-8-sig'));a.update({"GRM188R71C105KA12D":{"key":"GRM188R71C105KA12D","url":"https://www.digikey.com/en/products/detail/murata-electronics/GRM188R71C105KA12D/965914","sku":"490-3900-2-ND","price":"","qty":"4,039,426","age":"3 months ago","score":3},"RT0603BRD07560RL":{"key":"RT0603BRD07560RL","url":"https://www.digikey.com/en/products/detail/yageo/RT0603BRD07560RL/5139137","sku":"YAG1689CT-ND","price":"$0.11000","qty":"545","age":"2 months ago","score":6},"GRM32ER71E226KE15L":{"key":"GRM32ER71E226KE15L","url":"https://www.digikey.com/en/products/detail/murata-electronics/GRM32ER71E226KE15L/2039092","sku":"490-5313-1-ND","price":"$0.80000","qty":"24","age":"3 months ago","score":6}});json.dump(a,open('prices.json','w'))
