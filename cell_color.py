from collections import defaultdict
import datetime as dt
from const import CALENDAR_MONTH_REV, THIS_MONTH


def cell_color(wb):
    green_cell = defaultdict(lambda: defaultdict(list))
    red_cell = defaultdict(lambda: defaultdict(list))
    for sheet in wb.sheetnames:
        try:
            month, year, *kwargs = sheet.split()
            name_sheet = dt.datetime(int(year), CALENDAR_MONTH_REV[month], 1)
        except (ValueError, KeyError):
            print(f"Пропускаю лист для окрашивания(инфо лист/некорретная дата): {sheet!r}")
            continue
        if name_sheet >= THIS_MONTH:
            for row in wb[sheet].iter_rows(min_row = 2, min_col = 3):
                for cell in row:
                    if cell.fill.fill_type is not None:
                        if ((cell.fill.fgColor.type == 'theme' and cell.fill.fgColor.theme == 9 and round(cell.fill.fgColor.tint, 1) == 0.6) or
                                (cell.fill.fgColor.type == 'rgb' and cell.fill.fgColor.rgb[-6:].upper() == 'C6E0B4')):
                            green_cell[sheet][wb[sheet].cell(cell.row, 1).value].append(cell.value)
                        elif (cell.fill.fgColor.rgb[-6:].upper() == 'FF0000'):
                            red_cell[sheet][wb[sheet].cell(cell.row, 1).value].append(cell.value)
                        else:
                            raise 'Неверно окрашены ячейки(не тот формат)'

    return green_cell, red_cell
