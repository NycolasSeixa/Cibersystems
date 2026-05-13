from datetime import datetime as dt
import time

dat = dt.now()

# 1. Funcoes __________________________________________________ #
'''
print(dt.now())

print('Ano: ', dat.year)
print('Mes: ', dat.month)
print('Dia: ', dat.day)
print('Hora: ', dat.hour)
print('Minuto: ', dat.minute)
print('Segundo: ', dat.hour)
print('Microsegundo: ', dat.microsecond)
'''

# 2. strftime _________________________________________________ #
'''
print('Abrev Weekday: ', dat.strftime('%a'))
print('Full Weekday: ', dat.strftime('%A'))
print('Weekday as Decimal: ', dat.strftime('%w'))
print('Day of Month as Zero: ', dat.strftime('%d'))
# print('Day of Month as Decimal: ', dat.strftime('%-d'))
print('Abbreviated Month :', dat.strftime('%b'))
print('Full Month: ', dat.strftime('%B'))
print('Month as Zero: ', dat.strftime('%m'))
# print('Month as Decimal: ', dat.strftime('%-m'))
print('Year without Century as Zero: ', dat.strftime('%y'))
# print('Year without Century as Decimal: ', dat.strftime('%-y'))
print('Year with Century as Decimal: ', dat.strftime('%Y'))
print('Hour 24Clock as Zero: ', dat.strftime('%H'))
# print('Hour 24Clock as Decimal: ', dat.strftime('%-H'))
print('Hour 12Clock as Zero: ', dat.strftime('%I'))
# print('Hour 12Clock as Decimal: ', dat.strftime('%-I'))
print("Locale's AM or PM: ", dat.strftime('%p'))
print('Minute as Zero: ', dat.strftime('%M'))
# print('Minute as Decimal: ', dat.strftime('%-M'))
print('Second as Zero: ', dat.strftime('%S'))
# print('Second as Decimal: ', dat.strftime('%-S'))
print('Microsecond as Decimal: ', dat.strftime('%f'))
print('UTC offset: ', dat.strftime('%z'))
print('Time Zone: ', dat.strftime('%j'))
print('Day of the Year as Zero: ', dat.strftime('%j'))
# print('Day of the Year as Decimal: ', dat.strftime('%-j'))
print('Week Number of the Year, Sunday First: ', dat.strftime('%U'))
print('Week Number of the Year, Monday First: ', dat.strftime('%W'))
print("Locale's appropriate DT: ", dat.strftime('%c'))
print("Locale's appropriate D: ", dat.strftime('%x'))
print("Locale's appropriate T: ", dat.strftime('%X'))
print('Literal %: ', dat.strftime('%%'))
'''

# 3. Time Lib _________________________________________________ #
'''
agora = time.time()
time.sleep(1)
outroagora = time.time()
print(outroagora - agora)
'''