import math
import pytz
import pandas as pd
from Library import *
from datetime import datetime
from fpdf import FPDF
from Lines import *

#-------GET CURRENT TIME IN  UTC-------
now_utc = datetime.now(pytz.utc)
ghana = str(pytz.timezone('GMT'))

#--------GET DATA FROM FILE------------
data = pd.read_csv('Data.csv')

#-----------CONTROL SYMBOL---------
delta = "\u25B2"

#----CONVERT TABLE COLUMNS TO LIST-----
beacon_ids = data.Pid.to_list()
eastings = data.Easting.to_list()
northings = data.Northing.to_list()

#-----GET CONNECTING CO-ORDINATES------
pt_id = []
easts = []
north = []
for i in range(2):
    pt_id.append(beacon_ids[i])
    easts.append(eastings[i])
    north.append(northings[i])

pt_id.append(beacon_ids[len(data) - 2])
pt_id.append(beacon_ids[len(data) - 1])
easts.append(eastings[len(data) - 2])
easts.append(eastings[len(data) - 1])
north.append(northings[len(data) - 2])
north.append(northings[len(data) - 1])

#-------CREATE PDF FILE TO HOLD OUTPUT-----
FONT_CONSOLAS = "C:/Windows/Fonts/consola.ttf"

# --- Helper Functions ---
def load_font(pdf):
    """Load Consolas or fallback font with Unicode support"""
    try:
        # First try Consolas with Unicode support
        pdf.add_font("Consolas", "", FONT_CONSOLAS, uni=True)
        pdf.set_font("Consolas", size=12)
    except:
        # Fallback to built-in Courier if fonts not found
        print("Warning: Consolas font not found. Using Courier.")
        pdf.set_font("Courier", size=12)
    return pdf

def add_page_number(pdf):
    pdf.set_y(-15)
    pdf.set_font("Consolas", "", 8)  # <-- Corrected: style="", size=8
    pdf.cell(0, 10, f"Page {pdf.page_no()}", align="C")

pdf = FPDF()
pdf.set_auto_page_break(auto=True, margin=15)
pdf = load_font(pdf)
pdf.footer = lambda: add_page_number(pdf)  # Attach footer function

#----------DETERMINE LENGTH OF FIELDS FOR FORMATING-------
id_width = max(len(f'{ids:}') for ids in beacon_ids)
e_width = max(len(f'{ew:}') for ew in eastings)
n_width = max(len(f'{nw:}') for nw in northings)

# add page
pdf.add_page()

pdf.cell(0,5, "     GeoEye Geospatial Consult            Time in UTC: " + now_utc.strftime("%Y-%m-%d %H:%M:%S"), ln=True)
pdf.cell(0,5, "     +233249219236/+233208982112            Time Zone: " + ghana, ln=True)
pdf.cell(0,5, "     geoeyegeospatial@gmail.com               Country: Ghana", ln=True)
pdf.ln('')
pdf.cell(0,5, "                     SURVEY EX-DATA (Input Data)          Provincial No:.......", ln=True)
add_double_line(pdf,0,0.5,18,15)
pdf.cell(0,5, '                                                          Record Book          ', ln=True)
pdf.cell(0,5, '                           Co-ordinates         Comptn.   Description  Remarks ', ln=True)
add_thin_think_line(pdf,1,0.1,57,38)
pdf.cell(0,2,'',ln=True)
pdf.cell(0,5, '         Beacon          X(ft)         Y(ft)    Sheet No. No.   Page          ', ln=True)
add_thin_think_line(pdf,1,0.2,18,15)
pdf.cell(0,2,'',ln=True)
pdf.cell(0, 5, f'   {pt_id[0]:<{id_width}} {north[0]:>{n_width},.2f}   {easts[0]:>{e_width},.2f}', ln=True)
pdf.cell(0, 5, f'   {pt_id[3]:<{id_width}} {north[3]:>{n_width},.2f}   {easts[3]:>{e_width},.2f}', ln=True)
pdf.cell(0,2,'',ln=True)
add_double_line(pdf,0,0.5,18,15)
pdf.cell(0,2,'',ln=True)
pdf.ln(10)
pdf.cell(0,5, '                     CONNECTION CO-ORDINATES (Input Data)                   ',  ln=True)
add_double_line(pdf,0,0.5,18,15)
pdf.cell(0,2,'',ln=True)
pdf.cell(0,5, '                             Co-ordinates                                    ', ln=True)
pdf.cell(0,1,'',ln=True)
add_thin_think_line(pdf,0,0.1,62,88)
pdf.cell(0,8, '         Beacon           X(ft)         Y(ft)                                 ', ln=True)
add_thin_think_line(pdf,0,0.1,18,15)
pdf.cell(0,5,f'   {pt_id[0]:<{id_width}} {north[0]:>{n_width},.3f}  {easts[0]:>{e_width},.3f}', ln=True)
pdf.cell(0,5,f'   {pt_id[1]:<{id_width}} {north[1]:>{n_width},.3f}  {easts[1]:>{e_width},.3f}', ln=True)
pdf.cell(0,5,f'   {pt_id[2]:<{id_width}} {north[2]:>{n_width},.3f}  {easts[2]:>{e_width},.3f}', ln=True)
pdf.cell(0,5,f'   {pt_id[3]:<{id_width}} {north[3]:>{n_width},.3f}  {easts[3]:>{e_width},.3f}', ln=True)
add_double_line(pdf,0,0.5,18,15)
pdf.ln(10)
pdf.cell(0,5, '                     PARCEL CORNERS CO-ORDINATES (Input Data)              ', ln=True)
add_double_line(pdf,0,0.5,18,15)
pdf.cell(0,1,'',ln=True)
pdf.cell(0,5, '                          Co-ordinates                                     ', ln=True)
pdf.cell(0,1,'',ln=True)
add_thin_think_line(pdf,0,0.1,62,88)
pdf.cell(0,1,'',ln=True)
pdf.cell(0,5, '         Beacon           X(ft)        Y(ft)                              ', ln=True)
pdf.cell(0,1,'',ln=True)
add_thin_think_line(pdf,0,0.2,18,15)
pdf.cell(0,1,'',ln=True)
for i in range(1, len(data) - 1):
    pdf.cell(0,5, f'   {beacon_ids[i]:<{id_width}}  {northings[i]:>{n_width},.2f}  {eastings[i]:>{e_width},.2f}', ln=True)
add_double_line(pdf,1,0.5,18,15)

pdf.add_page()
pdf.ln(10)
pdf.cell(0,5, '                      BEACON INDEX (Input Data)            Provincial No:......', ln=True)
add_double_line(pdf,0,0.5,18,15)
pdf.cell(0,5, '                                                           Record Book         ', ln=True)
pdf.cell(0,5, '                               Co-ordinates       Comptn.  Description Remarks ', ln=True)
add_thin_think_line(pdf,1,0.1,55,36)
pdf.cell(0,1,'',ln=True)
pdf.cell(0,5, '         Beacon           X(ft)         Y(ft)   Sheet No. No.  Page   ', ln=True)
add_thin_think_line(pdf,1,0.2,18,15)
pdf.cell(0,1,'',ln=True)
for i in range(1, len(data) - 1):
    pdf.cell(0,5, f'   {beacon_ids[i]:<{id_width}}  {northings[i]:>{n_width},.2f}  {eastings[i]:>{e_width},.2f}', ln=True)
add_double_line(pdf,1,0.5,18,15)

#-----COMPUTE DEPARTURES AND LATITUDES OF CONNECTION PILLARS------
dep = []
lat = []
dep.append(easts[1] - easts[0])
dep.append(easts[3] - easts[2])
lat.append(north[1] - north[0])
lat.append(north[3] - north[2])

#----COMPUTE AZIMUTH OF CONNECTION PILLARS----
az = [] #index 0 for control to 1st point while index 1 for 4th to last control.
for i in range(len(dep)):
    az.append(azimuth(dep[i], lat[i]))

#----COMPUTE DISTANCES OF CONNECTION PILLARS---
dist = []
for i in range(len(dep)):
    dist.append(distance(dep[i], lat[i]))

#---DISPLAY AZIMUTH AND DISTANCE OF CONNECTION PILLARS---
pdf.add_page()
pdf.cell(0,5, '                      BEARING AND DISTANCE FROM CO-ORDINATES              ', ln=True)
pdf.cell(0,5, '                               (Connecting Pillars)                       ', ln=True)
add_double_line(pdf,1,0.5,10,15)
pdf.cell(0,1,'',ln=True)
pdf.cell(0,2,'',ln=True)
pdf.cell(0,5, f'From Point: {pt_id[0]:>12}    (A)             To Point: {pt_id[1]:>12} (B)',ln=True)
pdf.cell(0,1,'',ln=True)
pdf.cell(0,5, f'           Xa = {north[0]:>10,.2f}                           Ya = {easts[0]:>10,.2f}', ln=True)
pdf.cell(0,5, f'           Xb = {north[1]:>10,.2f}                           Yb = {easts[1]:>10,.2f}', ln=True)
add_thin_think_line(pdf,1,0.1,24,36)
pdf.cell(0,1,'',ln=True)
pdf.cell(0,5, f'      Xb - Xa =  {lat[0]:>{n_width},.2f}                      Yb - Ya = {dep[0]:>{e_width},.2f}', ln=True)
add_thin_think_line(pdf,1,0.1,24,36)
pdf.cell(0,3,'',ln=True)
pdf.cell(0,5, f'     Actual Bearing = {angle(az[0],0)}      Distance(S) = {dist[0]:,.2f}ft', ln=True)
add_thin_think_line(pdf,1,0.2,10,15)
pdf.cell(0,3,'',ln=True)
pdf.cell(0,5, f'From Point: {pt_id[2]:>12}   (A)             To Point: {pt_id[3]:>12} (B)', ln=True)
pdf.cell(0,2,'',ln=True)
pdf.cell(0,5, f'           Xa = {north[2]:>10,.2f}                           Ya = {easts[2]:>10,.2f}', ln=True)
pdf.cell(0,5, f'           Xb = {north[3]:>10,.2f}                           Yb = {easts[3]:>10,.2f}', ln=True)
add_thin_think_line(pdf,0,0.1,24,37)
pdf.cell(0,5, f'      Xb - Xa = {lat[1]:>{n_width},.2f}                      Yb - Ya = {dep[1]:>{e_width},.2f}', ln=True)
add_thin_think_line(pdf,1,0.1,24,37)
pdf.cell(0,3,'',ln=True)
pdf.cell(0,5, f'     Actual Bearing = {angle(az[1],0)}      Distance(S) = {dist[1]:,.2f}ft', ln=True)
pdf.cell(0,1,'',ln=True)
add_double_line(pdf,1,0.5,10,15)

#----CREATE NEW DATA EXCLUDING THE FIRST AND LAST CONTROL POINTS-----
new_data = data.iloc[1:len(data) - 1]

#----CONVERT NEW DATA COLUMNS INTO ARRAYS OR LIST----
x = new_data.Easting.tolist()
y = new_data.Northing.tolist()
point_id = new_data.Pid.tolist()

#----REPEAT FIRST COORDINATES---
x.append(new_data.Easting.tolist()[0])
y.append(new_data.Northing.tolist()[0])
point_id.append(new_data.Pid.tolist()[0])

#---COMPUTE DEPARTURES AND LATITUDES OF REMAINING COURSES---
nw_dep = []
nw_lat = []
for i in range(len(x) - 1):
    nw_dep.append(x[i + 1] - x[i])
    nw_lat.append(y[i + 1] - y[i])

#----COMPUTE AZIMUTH OF COURSES----
nw_az = []
for i in range(len(nw_dep)):
    nw_az.append(azimuth(nw_dep[i], nw_lat[i]))

#----COMPUTE DISTANCES OF COURSES---
nw_dist = []
for i in range(len(nw_dep)):
    nw_dist.append(distance(nw_dep[i], nw_lat[i]))

#---DISPLAY AZIMUTH AND DISTANCE OF COURSES---
pdf.ln(10)
pdf.cell(0,5, '                      BEARING AND DISTANCE FROM CO-ORDINATES              ', ln=True)
pdf.cell(0,5, '                               (Boundary Pillars)                         ', ln=True)
add_double_line(pdf,0,0.5,10,15)
pdf.cell(0,2,'',ln=True)
for i in range(len(nw_dep)- 1):
    pdf.cell(0,5, f'From Point: {point_id[i]:>12}   (A)             To Point: {point_id[i+1]:>12}   (B)',ln=True)
    pdf.cell(0,2,'',ln=True)
    pdf.cell(0,5, f'           Xa = {y[i]:>10,.2f}                           Ya = {x[i]:>10,.2f}',ln=True)
    pdf.cell(0,5, f'           Xb = {y[i+1]:>10,.2f}                           Yb = {x[i+1]:>10,.2f}',ln=True)
    add_thin_think_line(pdf,0,0.1,24,36)
    pdf.cell(0,5, f'      Xb - Xa =  {nw_lat[i]:>{n_width},.2f}                      Yb - Ya = {nw_dep[i]:>{e_width},.2f}',ln=True)
    add_thin_think_line(pdf,0,0.1,24,36)
    pdf.cell(0,3,'',ln=True)
    pdf.cell(0,5, f'     Actual Bearing = {angle(nw_az[i],0)}      Distance(S) = {nw_dist[i]:,.2f}ft', ln=True)
    pdf.cell(0,1,'',ln=True)
    add_thin_think_line(pdf,1,0.2,10,15)
    pdf.cell(0,3,'',ln=True)
#---------------------ADD LAST LINE-----------------
num = len(nw_dep)-1
pdf.cell(0,5, f'From Point: {point_id[num]:>12}   (A)             To Point: {point_id[0]:>12}   (B)', ln=True)
pdf.cell(0,2,'',ln=True)
pdf.cell(0,5, f'           Xa = {y[num]:>10.2f}                           Ya = {x[num]:>10.2f}', ln=True)
pdf.cell(0,5, f'           Xb = {y[0]:>10.2f}                           Yb = {x[0]:>10.2f}', ln=True)
add_thin_think_line(pdf,0,0.1,24,37)
pdf.cell(0,5, f'      Xb - Xa = {nw_lat[num]:>10.2f}                      Yb - Ya = {nw_dep[num]:>10.2f}', ln=True)
add_thin_think_line(pdf,0,0.1,24,37)
pdf.cell(0,1,'',ln=True)
pdf.cell(0, 5, f'     Actual Bearing = {angle(nw_az[num],0)}      Distance(S) = {nw_dist[num]:,.2f}ft', ln=True)
pdf.cell(0,1,'',ln=True)
add_double_line(pdf,0,0.5,10,15)

#---------------------COMPUTE PLAN DATA---------------
pdf.add_page()
pdf.cell(0,5, '                      PLAN DATA SHEET                    Provincial No:........',ln=True)
pdf.cell(0,5, '       (Bearings, Distances, Areas, Arcs, Radii etc)           Plan No:........',ln=True)
pdf.cell(0,1,'',ln=True)
add_double_line(pdf,0,0.5,10,15)
pdf.cell(0,1,'',ln=True)
pdf.cell(0,5, "       From                To              Bearing     Distance(ft)   Remarks    ",ln=True)
add_thin_think_line(pdf,1,0.2,10,15)
pdf.cell(0,3,'',ln=True)
pdf.cell(0,5,f"{pt_id[0]:<{id_width}}  {pt_id[1]:>{id_width}} {degmin_angle(az[0],0):>15}{dist[0]:>12,.1f}'   Connection",ln=True)
pdf.cell(0,1,'',ln=True)
pdf.cell(0,5,f"{pt_id[2]:<{id_width}}  {pt_id[3]:>{id_width}} {degmin_angle(az[1],0):>15}{dist[1]:>12,.1f}'   Connection",ln=True)
add_thin_think_line(pdf,1,0.1,10,15,(255,0,0))
pdf.cell(0,2,'',ln=True)
for i in range(len(point_id) - 1):
    frm_sta = point_id[i]
    azimuth = nw_az[i]
    cs_dist = nw_dist[i]
    to_sta  = point_id[i + 1]
    header = f"{frm_sta:<{id_width}}   {to_sta:<{id_width}}{degmin_angle(azimuth,1):>15}{cs_dist:>10,.1f}'   Plot Boundary"
    pdf.cell(0,5,f"{header}", ln=True)
    pdf.cell(0,1,'',ln=True)
add_double_line(pdf,0,0.5,10,15,(0,0,0))

#-------------------COMPUTE PLAN AREA----------------
# Compute plus and minus array
new_x = [i - min(x) for i in x]
new_y = [i - min(y) for i in y]

plus = []
minus = []
for i in range(len(new_x) - 1):
    plus.append(new_x[i] * new_y[i + 1])
    minus.append(new_y[i] * new_x[i + 1])
    plus.append(0)
    minus.append(0)

# Compute sum of plus and minus
plus_sum = sum(plus)
minus_sum = sum(minus)

# Compute Area
pm_diff = abs(plus_sum - minus_sum)
area = 0.5 * pm_diff
acreage = area/((66**2) * 10)
hect = area/107639.104

pdf.add_page()
pdf.cell(0, 5, '                      AREA COMPUTATION BY CO-ORDINATES          ', ln=True)
add_double_line(pdf,0,0.5,10,15)
pdf.cell(0,2,'',ln=True)
pdf.cell(0,5, '                                                       Double Area ', ln=True)
add_thin_think_line(pdf,1,0.1,116,25)
pdf.cell(0,2,'',ln=True)
pdf.cell(0,5,'     Beacon             X            Y          Plus(XY)        Minus(YX) ', ln=True)
add_thin_think_line(pdf,1,0.2,10,15)
pdf.cell(0,2,'',ln=True)
for i in range(len(new_x)):
    station_id = point_id[i]
    xcoord = x[i]
    ycoord = y[i]
    xy = plus[i]
    yx = minus[i]
    if i == 0:
        header = f"{station_id:<{id_width}}  {ycoord:>{n_width},.2f}   {xcoord:>{e_width},.2f}"
        pdf.cell(0,5,f'{header}', ln=True)
        pdf.cell(0,1,'',ln=True)
    else:
        header = f"{station_id:<{id_width}}  {ycoord:>{n_width},.2f}   {xcoord:>{e_width},.2f}   {xy:>10,.2f}    {yx:>12,.2f}"
        pdf.cell(0,5, f'{header}', ln=True)
        pdf.cell(0,1,'',ln=True)
add_thin_think_line(pdf,1,0.2,10,15)
pdf.cell(0,2,'',ln=True)
pdf.cell(0,5, f"                                    Sum ={plus_sum:>{id_width},.2f}{minus_sum:>{id_width},.2f}", ln=True)
add_thin_think_line(pdf,0,0.1,112,10)
pdf.cell(0,1,'',ln=True)
pdf.cell(0,5, f"                                  |plus - minus| = {pm_diff:,.2f} (Double Area) ", ln=True)
pdf.cell(0,5, f"                                            Area = 0.5 x {pm_diff:.3f}          ", ln=True)
pdf.cell(0,5, f'                                            Area = {area:,.2f}ft                ', ln=True)
pdf.cell(0,5, f"                                                 = {acreage:.2f} Acres          ", ln=True)
pdf.cell(0,5, f"                                                 = {hect:.2f} Hectares          ", ln=True)
add_double_line(pdf,0,0.5,10,15)
pdf.output('Cadastral Output.pdf')
print('Done!')