"""Check the arithmetic relationships in the educational tables actually published."""
from html.parser import HTMLParser
from pathlib import Path
from decimal import Decimal
import re

class Tables(HTMLParser):
 def __init__(self):super().__init__();self.rows=[];self.row=None;self.cell=None
 def handle_starttag(self,tag,attrs):
  if tag=='tr':self.row=[]
  if tag in ('td','th'):self.cell=''
 def handle_data(self,data):
  if self.cell is not None:self.cell+=data
 def handle_endtag(self,tag):
  if tag in ('td','th') and self.cell is not None:self.row.append(self.cell.strip());self.cell=None
  if tag=='tr':self.rows.append(self.row);self.row=None

def rows(slug):
 p=Tables();source=Path('aprende-'+slug+'.html').read_text();p.feed(re.search(r'<table\b.*?</table>',source,re.S)[0]);return p.rows[1:]
def n(s):return Decimal(s.replace('RD$','').replace(',','').replace('%','').replace('−','-'))
def amounts(slug):return {row[0]:n(row[1]) for row in rows(slug)}

r=amounts('capital-intereses-total')
assert r['Diez cuotas × RD$1,400']==10*1400
assert r['Diferencia sobre el capital']==r['Diez cuotas × RD$1,400']-r['Capital y neto recibido']
assert r['Interés total sobre el capital']==100*r['Diferencia sobre el capital']/r['Capital y neto recibido']
r={row[0]:list(map(n,row[1:])) for row in rows('comparar-prestamos')}
for i in (0,1):
 assert r['Número de pagos'][i]*r['Cuota'][i]==r['Suma de cuotas'][i]
 assert r['Suma de cuotas'][i]-r['Neto recibido'][i]==r['Diferencia sobre el capital'][i]
for row in rows('fondo-imprevistos'):assert n(row[0])*n(row[1])==n(row[2])
r=amounts('presupuesto-cuotas-semanales');assert sum(list(r.values())[:-1])==r['Margen restante']
for row in rows('conciliar-pagos'):assert n(row[1])==n(row[2])
r=rows('entender-amortizacion');balance=sum(n(row[2]) for row in r)
for row in r:
 assert n(row[1])==n(row[2])+n(row[3]);balance-=n(row[2]);assert balance==n(row[4])
assert balance==0
r=rows('ingresos-variables')
for row in r:assert n(row[1])-n(row[2])==n(row[3])
assert sum(n(row[1]) for row in r)/len(r)==5000
assert n(r[2][3])-900==-400
case=Tables()
page=Path('aprende-ingresos-variables.html').read_text()
case.feed(re.search(r'<table id="caso-caja-por-fecha">.*?</table>',page,re.S)[0])
balance=0
for day,movement,amount,projected in case.rows[1:]:
 balance+=n(amount);assert balance==n(projected),day
assert [n(row[3]) for row in case.rows[1:]]==[1500,550,-350,-750,1450]

r=amounts('pago-anticipado');assert r['Capital pendiente']+r['Intereses a la fecha']+r['Otros cargos']==r['Total de liquidación']
r=amounts('renovar-reenganchar');assert r['Capital de la nueva operación']-r['Aplicación documentada al préstamo anterior']==r['Dinero nuevo recibido']
r=amounts('ventas-capital-ganancia');assert r['Ventas cobradas']-r['Costo de lo vendido']==r['Margen bruto'];assert r['Margen bruto']-r['Entrega al cliente y empaque de venta']==r['Resultado antes de otras partidas']
print('PASS: arithmetic of the 10 educational tables, capital balances, comparisons and cash-flow margins; human review remains pending')
