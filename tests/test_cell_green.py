from openpyxl import Workbook
import datetime as dt
from cell_color import cell_color
from openpyxl.styles import PatternFill, Color
from const import THIS_MONTH, CALENDAR_MONTH, CALENDAR_MONTH_REV

def test_cell_color():
    wb = Workbook()
    ws = wb.active
    sheet_name=f'{CALENDAR_MONTH[THIS_MONTH.month]} {THIS_MONTH.year}'
    month = THIS_MONTH.month
    ws.title = sheet_name

    ws["A2"] = 'Serg'
    ws["A3"] = 'Rita'
    ws["A4"] = 'Dima'
    ws["A5"] = 'Rigina'
    ws["A6"] = "Oleg"

    ws["B2"] = dt.datetime.strptime(f"16.{month}.2026", "%d.%m.%Y")
    ws["B3"] = dt. datetime.strptime(f'18.{month}.2026', '%d.%m.%Y')
    ws["B4"] = dt. datetime.strptime(f'20.{month}.2026', '%d.%m.%Y')
    ws["B5"] = dt.datetime.strptime(f'29.{month}.2026', '%d.%m.%Y')
    ws["B6"] = dt.datetime.strptime(f'29.{month}.2026', '%d.%m.%Y')

    ws["C2"] = dt.datetime.strptime(f'17.{month}.2026', '%d.%m.%Y')
    ws["C3"] = dt.datetime.strptime(f'23.{month}.2026', '%d.%m.%Y')
    ws["C4"] = dt.datetime.strptime(f'28.{month}.2026', '%d.%m.%Y')
    ws["C5"] = dt.datetime.strptime(f'30.{month}.2026', '%d.%m.%Y')
    ws["C6"] = dt.datetime.strptime(f'30.{month}.2026', '%d.%m.%Y')
    green = PatternFill(fill_type="solid", start_color="C6E0B4", end_color="C6E0B4")
    red = PatternFill(fill_type="solid", start_color="FF0000", end_color="FF0000")
    green_theme = PatternFill(fill_type="solid", fgColor=Color(theme=9, tint=0.5999938962981048))


    ws["B2"].fill = green
    ws["C2"].fill = green_theme
    ws["B4"].fill = red
    ws["C4"].fill = red

    result_green, result_red = cell_color(wb)

    assert ws["A2"].value in result_green[sheet_name]
    assert ws["A4"].value in result_red[sheet_name]
    assert ws["A5"].value not in [result_green[sheet_name], result_red[sheet_name]]
    assert ws["A6"].value not in result_green[sheet_name] and ws["A6"].value not in result_red[sheet_name]
    assert dt.datetime.strptime(f"16.{month}.2026", "%d.%m.%Y") in result_green[sheet_name][ws["A2"].value]
    assert dt.datetime.strptime(f"17.{month}.2026", "%d.%m.%Y") in result_green[sheet_name][ws["A2"].value]
    assert dt.datetime.strptime(f"20.{month}.2026", "%d.%m.%Y") in result_red[sheet_name][ws["A4"].value]